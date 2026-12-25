# Systemuebersicht (Community-Sicht)

Diese Seite fasst alle laufenden Bausteine oeffentlich und ohne interne
Zugangsdaten zusammen.

## RSI-Loop

- **Drain-Lanes A/B**: zwei parallele Arbeitsstraenge mit Modell-Kaskade,
  isolierten Browser-Profilen und automatischer Ueberwachung.
- **Verifikation**: jede Aenderung muss Tests/Verify bestehen; nur gepruefte
  Ergebnisse werden uebernommen, Fehler werden als Lernsignal gespeichert.
- **RSI-Memory & Hindsight**: Fehlermuster und Runden-Ergebnisse werden
  gesammelt, damit wiederkehrende Fehler nicht endlos wiederholt werden.
- **OpenEvolve / Hermes**: periodische Such-/Lernlaeufe fuer Routing- und
  Verbesserungsideen.
- **CEO-Ledger & Context-Guard**: Uebergaben, Heartbeats, Schwellen und
  Stilllegung alter Threads sind automatisiert und nachvollziehbar.
- **Browser-Keeper**: haelt dedizierte Drain-Browser online und entfernt
  verwaiste Agent-Tabs, ohne den normalen Browser der Nutzer:innen anzufassen.

## Community-Plattform

- **Discord**: Austausch, Showcase, Hilfe, Updates, Mitmachen.
- **Telegram-Bot**: RAG-Antworten auf Basis der Wissensbasis.
- **LangBot**: lokale Bot-Plattform mit Wissensbasis und FreeLLMAPI-Anbindung.
- **GitHub**: offene Plaene, Issues, Digest und Beitraege.
- **RSI Live Digest**: automatisch erzeugter Fortschrittsbericht
  (`docs/RSI_LIVE.md` + `docs/rsi_live.json`).
- **Community-Wachstumsplan**: Wochenrhythmus, Funnel, Metriken und
  Leitplanken in [COMMUNITY_GROWTH.md](COMMUNITY_GROWTH.md).

## Wie alles zusammenspielt

1. Community-Ideen und Hilfe-Threads werden zu GitHub-Issues.
2. Gepruefte Issues werden zu kleinen, testbaren Backlog-Aufgaben.
3. Der RSI-Loop setzt sie um, verifiziert sie und dokumentiert Ergebnisse.
4. Der Digest macht Fortschritt und Engpaesse transparent.
5. Antworten und Guides landen in der Wissensbasis und helfen der Community.

Leitplanken: keine Secrets/personenbezogenen Daten, kein Spam/keine
unaufgeforderten DMs, KI-Unterstuetzung transparent kennzeichnen.
