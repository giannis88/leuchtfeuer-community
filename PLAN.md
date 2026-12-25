# Community-Plattform: 30-Tage-Plan

## Ziel

Eine Plattform mit Gleichgesinnten aufbauen, die drei Dinge verbindet:

1. **Nutzen**: Hilfe, Guides und Tools (3D-Druck, Making, AI-Automatisierung).
2. **Zugehoerigkeit**: Discord als Ort fuer Austausch, Showcase und gemeinsame Projekte.
3. **Traegheit**: offene Repos, transparente Finanzen und Unterstuetzung durch Spenden/Foerderung.

## Phase 1 (Woche 1): Fundament lokal

- [x] LangBot-Quellcode lokal verfuegbar machen
- [ ] Lokale LangBot-Instanz starten (Dashboard `127.0.0.1:5300`)
- [ ] Provider anbinden: lokales Strata (`:8080`) fuer sensible/private Themen,
      FreeLLMAPI (`:3001`) nur fuer oeffentliche FAQ, Paid nur als gedeckelter Fallback
- [ ] 20-30 FAQ-/Guide-Eintraege aus vorhandenen Inhalten in die Knowledge Base
- [ ] Moderations- und Datenschutz-Guardrails konfigurieren:
      - Bot antwortet nur auf `@mention` oder im Hilfe-Kanal
      - keine Write-/Shell-/Filesystem-Tools im oeffentlichen Bot
      - Rate-Limits und Prompt-Injection-Filter
      - keine Preise/Lieferzusagen ohne Hinweis auf offizielle Quelle + HITL-Ticket

**Blocker an dieser Stelle (nur User-Schritt):** Discord-Server + Bot-Token,
Telegram-Bot-Token, ggf. Instagram/Facebook-Anbindung. Login/2FA/AGB muessen
vom Kontoinhaber bestaetigt werden.

## Phase 2 (Woche 2): Kanaele live

- [ ] Discord-Hub mit klaren Kanaelen: `#willkommen`, `#showcase`, `#hilfe-3d-druck`,
      `#ai-automatisierung`, `#updates`, `#mitmachen`
- [ ] Telegram-Broadcast-Kanal (Opt-in) + Diskussionsgruppe
- [ ] Bot in Staging testen, dann oeffentlich schalten
- [ ] Contributing-Guide, Code of Conduct, Good-First-Issues veroeffentlichen

## Phase 3 (Woche 3-4): Wachstum und Inhalte

- [ ] 3 Kurzvideos/Woche ueber Leuchtfeuer, Distribution ueber vorhandenes `verteiler`-Tool
- [ ] Woechentlicher Community-Digest (Highlights, geloeste Fragen, neue Projekte)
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

1. Discord-/Telegram-Konten und Bot-Tokens anlegen (User-Login/2FA)
2. Lokale LangBot-Instanz starten und Knowledge Base befuellen
3. Oeffentliches Repo und Contribution-Wege aktivieren
4. Erste 10 Mitstreiter direkt ansprechen (persoenlich, opt-in)
