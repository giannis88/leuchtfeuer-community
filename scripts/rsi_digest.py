#!/usr/bin/env python3
"""Generate the public RSI live digest for the Leuchtfeuer Community repo.

Reads only local drain telemetry JSON/JSONL and writes public-safe summaries
(no secrets, no personal data, no absolute host paths). Use --publish to commit
and push docs/RSI_LIVE.md + docs/rsi_live.json if they changed.
"""
from __future__ import annotations

import argparse
import collections
import json
import os
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FACTORY = Path(os.environ.get("RSI_FACTORY_DIR") or r"C:\Users\giova\Tools\stack-dev-factory")
OUT_MD = ROOT / "docs" / "RSI_LIVE.md"
OUT_JSON = ROOT / "docs" / "rsi_live.json"


def _load(path: Path, default):
    try:
        return json.loads(path.read_text(encoding="utf-8-sig"))
    except Exception:
        return default


def _tail_jsonl(path: Path, max_lines: int = 500) -> list[dict]:
    try:
        lines = path.read_text(encoding="utf-8", errors="replace").splitlines()[-max_lines:]
    except OSError:
        return []
    rows = []
    for line in lines:
        try:
            obj = json.loads(line)
        except Exception:
            continue
        if isinstance(obj, dict):
            rows.append(obj)
    return rows


def _latest_reports(limit: int = 2) -> list[dict]:
    found = []
    for sub in ("reports", "reports/lane_b"):
        base = FACTORY / sub
        if not base.is_dir():
            continue
        for p in base.glob("drain_*.json"):
            try:
                found.append((p.stat().st_mtime, p))
            except OSError:
                continue
    found.sort(reverse=True)
    out = []
    seen = set()
    for _, p in found:
        try:
            d = json.loads(p.read_text(encoding="utf-8-sig"))
        except Exception:
            continue
        key = str(p.resolve()).lower()
        if key in seen:
            continue
        seen.add(key)
        out.append({
            "file": p.name,
            "stop_reason": d.get("stop_reason") or "unknown",
            "finished_utc": d.get("finished_utc") or d.get("started_utc") or "",
            "results": len(d.get("results") or []),
        })
        if len(out) >= limit:
            break
    return out


def collect() -> dict:
    prog_a = _load(FACTORY / "progress.json", {}) or {}
    prog_b = _load(FACTORY / "state" / "lane_b" / "progress.json", {}) or {}
    rows = _tail_jsonl(FACTORY / "round_metrics.jsonl", 500)
    outcomes = collections.Counter(str(r.get("outcome") or "unknown") for r in rows)
    failures = collections.Counter(
        str(r.get("failure_category") or "unknown") for r in rows
        if str(r.get("outcome") or "") != "adopted" and r.get("failure_category")
    )
    adopted_tasks = collections.Counter(
        str(r.get("task_id") or "unknown") for r in rows if str(r.get("outcome") or "") == "adopted"
    )
    total = len(rows)
    adopted = outcomes.get("adopted", 0)
    return {
        "generated_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "sample_rounds": total,
        "outcomes": dict(outcomes),
        "adoption_rate_pct": round((adopted / total * 100.0), 1) if total else 0.0,
        "top_failure_categories": failures.most_common(5),
        "top_adopted_tasks": adopted_tasks.most_common(5),
        "progress": {
            "curated_completed": len(prog_a.get("completed_curated") or []),
            "self_directed_round": int(prog_a.get("self_directed_round") or 0),
            "lane_b_self_directed_round": int(prog_b.get("self_directed_round") or 0),
        },
        "latest_rounds": _latest_reports(2),
    }


def render_md(d: dict) -> str:
    oc = d["outcomes"]
    lines = [
        "# RSI Live Digest",
        "",
        f"Stand (UTC): `{d['generated_utc']}` — automatisch aus der lokalen Drain-Telemetrie erzeugt.",
        "",
        "## Fortschritt",
        f"- **{d['progress']['curated_completed']}** kuratierte Aufgaben abgeschlossen",
        f"- **{d['progress']['self_directed_round']}** selbstgesteuerte RSI-Runden (Lane A) · **{d['progress']['lane_b_self_directed_round']}** (Lane B)",
        f"- Letzte **{d['sample_rounds']}** Runden: **{oc.get('adopted', 0)}** adopted · **{oc.get('reverted', 0)}** reverted · **{oc.get('rejected', 0)}** rejected",
        f"- Adoption Rate im Fenster: **{d['adoption_rate_pct']} %**",
        "",
        "## Zuletzt angenommene Verbesserungen",
    ]
    if d["top_adopted_tasks"]:
        for task, n in d["top_adopted_tasks"]:
            lines.append(f"- `{task}` (×{n})")
    else:
        lines.append("- (noch keine Daten im Fenster)")
    lines += ["", "## Aktuelle Engpaesse (transparent)"]
    if d["top_failure_categories"]:
        for cat, n in d["top_failure_categories"]:
            lines.append(f"- `{cat}`: {n} Versuche")
    else:
        lines.append("- keine bekannten Engpaesse im Fenster")
    lines += ["", "## Letzte Drain-Laeufe"]
    for r in d["latest_rounds"]:
        lines.append(f"- `{r['finished_utc']}` · Stop: `{r['stop_reason']}` · Ergebnisse: {r['results']}")
    lines += [
        "",
        "## So hilfst du dem RSI-Loop",
        "- **Ideen & Wünsche** als GitHub-Issue einreichen — sie werden zu Aufgaben im Backlog.",
        "- **Fehlerberichte** mit reproduzierbaren Schritten helfen, Engpaesse schneller zu schliessen.",
        "- **Guides, Druckprofile, FAQ-Antworten** beantworten wiederkehrende Fragen und werden Wissen fuer alle.",
        "- **Testpilot:innen** gesucht: neue Tools/Profile ausprobieren und Rueckmeldung geben.",
        "",
        "Links: [Discord](https://discord.gg/GdrUZdpCje) · [Telegram-Bot](https://t.me/LeuchtfeuerCommunityBot) · [Beitragen](../CONTRIBUTING.md)",
        "",
    ]
    return "\n".join(lines)


def publish(paths: list[Path], message: str) -> int:
    subprocess.run(["git", "-C", str(ROOT), "add", *[str(p) for p in paths]], check=True)
    diff = subprocess.run(["git", "-C", str(ROOT), "diff", "--cached", "--quiet"])
    if diff.returncode == 0:
        return 0
    ident = subprocess.run(["git", "-C", str(ROOT), "config", "user.email"], capture_output=True, text=True).stdout.strip()
    if not ident:
        subprocess.run(["git", "-C", str(ROOT), "config", "user.email", "community-bot@leuchtfeuer.local"], check=True)
        subprocess.run(["git", "-C", str(ROOT), "config", "user.name", "Leuchtfeuer Community Bot"], check=True)
    subprocess.run(["git", "-C", str(ROOT), "commit", "-m", message], check=True)
    subprocess.run(["git", "-C", str(ROOT), "push"], check=True)
    return 0


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--publish", action="store_true", help="git commit+push if changed")
    args = ap.parse_args()
    data = collect()
    OUT_MD.parent.mkdir(parents=True, exist_ok=True)
    OUT_MD.write_text(render_md(data), encoding="utf-8")
    OUT_JSON.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"wrote {OUT_MD.name} ({data['sample_rounds']} rounds, adopted={data['outcomes'].get('adopted', 0)})")
    if args.publish:
        return publish([OUT_MD, OUT_JSON], "chore: update RSI live digest")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
