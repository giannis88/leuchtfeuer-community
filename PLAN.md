# Community-Plattform: 30-Tage-Plan

## Ziel

Eine Plattform mit Gleichgesinnten aufbauen, die drei Dinge verbindet:

1. **Nutzen**: Hilfe, Guides und Tools (3D-Druck, Making, AI-Automatisierung).
2. **Zugehoerigkeit**: Discord als Ort fuer Austausch, Showcase und gemeinsame Projekte.
3. **Traegheit**: offene Repos, transparente Finanzen und Unterstuetzung durch Spenden/Foerderung.

## Phase 1 (Woche 1): Fundament lokal

- [x] LangBot-Quellcode lokal verfuegbar machen
- [x] Lokale LangBot-Instanz starten (Dashboard `127.0.0.1:5300`)
- [x] Provider anbinden: FreeLLMAPI (`:3001`) fuer oeffentliche FAQ; Paid nur als gedeckelter Fallback
- [ ] 20-30 FAQ-/Guide-Eintraege aus vorhandenen Inhalten in die Knowledge Base
      (aktuell 4 Dokumente; RSI-Digest/Wachstumsleitfaden als naechste Kandidaten)
- [ ] Moderations- und Datenschutz-Guardrails konfigurieren:
      - Bot antwortet nur auf `@mention` oder im Hilfe-Kanal
      - keine Write-/Shell-/Filesystem-Tools im oeffentlichen Bot
      - Rate-Limits und Prompt-Injection-Filter
      - keine Preise/Lieferzusagen ohne Hinweis auf offizielle Quelle + HITL-Ticket

**Blocker an dieser Stelle (nur User-Schritt):** Discord-Server + Bot-Token,
Telegram-Bot-Token, ggf. Instagram/Facebook-Anbindung. Login/2FA/AGB muessen
vom Kontoinhaber bestaetigt werden.

## Phase 2 (Woche 2): Kanaele live

- [x] Discord-Hub mit klaren Kanaelen: `#willkommen`, `#showcase`, `#hilfe-3d-druck`,
      `#ai-automatisierung`, `#updates`, `#mitmachen`
- [x] Telegram-Bot live (`@LeuchtfeuerCommunityBot`, RAG-Wissensbasis)
- [x] Bot in Staging getestet und oeffentlich geschaltet
- [x] Contributing-Guide, Code of Conduct, Good-First-Issues veroeffentlicht

## Phase 3 (Woche 3-4): Wachstum und Inhalte

- [ ] 3 Kurzvideos/Woche ueber Leuchtfeuer, Distribution ueber vorhandenes `verteiler`-Tool
- [x] Woechentlicher Community-Digest: automatischer [RSI Live Digest](docs/RSI_LIVE.md) + Wachstumsplan [docs/COMMUNITY_GROWTH.md](docs/COMMUNITY_GROWTH.md)
- [ ] 10-20 echte Maker/Entwickler aus bestehenden Kontakten/Communities einladen
      (nur persoenlich/opt-in, keine Massen-DMs)
- [ ] Matrix-Spiegel fuer Datensouveraenitaet
- [ ] Metriken: aktive Mitglieder/Woche, Retention, geloeste FAQ-Rate, Beitragszahl

## Phase 4: Unterstuetzung, Spenden, Foerderung

Reihenfolge nach Aufwand und Wirkung:

1. **GitHub Sponsors** (Repo-Sponsoring; Auszahlung nur in unterstuetzten Regionen;
   Bank-/Steuerdaten hinterlegt der Kontoinhaber)
2. **Ko-fi / Patreon / Liberapay** fuer kleine wiederkehrende Beitraege
3. **Open Collective** mit Fiscal Host (z. B. Open Source Collective, 10 % Host-Fee)
   fuer transparente Projektbudgets
4. **Foerderung**: Prototype Fund (Deutschland, Open Source mit gesellschaftlichem
   Nutzen, bis ca. 47.500 EUR pro Projekt/Team) und weitere Open-Source-/Civic-Tech-
   Foerderungen pruefen
5. **Steuerlich absetzbar** (optional, spaeter): Verein/gGmbH oder Partnerorganisation;
   vorher Rechts-/Steuerberatung, keine falschen Versprechen

**Grundsatz:** Kernfunktionen bleiben kostenlos. Spenden finanzieren Hosting,
Tools und Zeit fuer Moderation/Entwicklung; alle Einnahmen und Kosten werden
oeffentlich dokumentiert.

## Was wir mit Unterstuetzung erreichen

- Eigene Kanaele und Daten statt Abhaengigkeit von einer Plattform
- Reputation und Reichweite durch Nuetzlichkeit und Open Source
- Partnerschaften mit Maker-Spaces, Kommunen, Initiativen und Entwicklern
- Genug Budget fuer Hosting und kleine Aufwandsentschaedigungen
- Langfristig: gemeinnuetzige Struktur fuer groessere Foerderungen und Spenden

## Sofort naechste Schritte

1. [x] Discord-/Telegram-Bots live anbinden
2. [ ] Knowledge Base von 4 auf 20-30 Eintraege ausbauen (FAQ, RSI, Guides)
3. [x] Oeffentliches Repo und Contribution-Wege aktivieren (Issues/Discussions)
4. [ ] Erste 10 Mitstreiter direkt ansprechen (persoenlich, opt-in)
