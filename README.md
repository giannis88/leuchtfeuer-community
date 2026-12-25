# Leuchtfeuer Community

Offene Community-Plattform fuer Gleichgesinnte rund um:

- **3D-Druck & Making**: praktische Guides, Druckprofile, Design-Ideen
- **AI & Automatisierung**: Agenten, Workflows, lokale Tools, Open Source
- **Leuchtfeuer**: Erklaervideos zu Energie, Natur und Alltag

Ziel: eine **eigene, dauerhafte Plattform** aufzubauen, auf der Mitglieder sich helfen,
Wissen teilen, gemeinsame Projekte starten und das Projekt durch Transparenz und
Unterstuetzung tragen koennen.

## Bausteine

- **Community-Hub**: Discord-Server als Wissens- und Hilfs-Hub (Threads/Foren, Showcase, Updates)
- **Broadcast**: Telegram-Kanal fuer Neuigkeiten und neue Videos (nur Opt-in)
- **Bruecke**: Matrix als offener, datensouveraener Spiegel
- **Open Source**: oeffentliche Repos, Issues und Diskussionen fuer nachvollziehbare Entwicklung
- **AI-Assistent**: LangBot-basierter Hilfe-Bot, nur auf Anfrage (`@mention`/Hilfe-Kanal),
  mit Human-Eskalation und ohne Schreibzugriff auf interne Systeme
- **Content-Flywheel**: Videos und Guides erzeugen Reichweite, die Community erzeugt
  Feedback und neue Inhalte

## Grundsaetze

- Keine unaufgeforderten DMs, kein Cold-Outreach, kein Spam.
- Datenschutz ernst nehmen: keine personenbezogenen Daten an Trainings-APIs,
  Opt-in fuer jeden Broadcast, Loeschfristen dokumentieren.
- KI-Assistenz wird transparent gekennzeichnet; bei Preisen, Vertraegen und
  heiklen Themen entscheidet ein Mensch.
- Offene Regeln, offene Finanzen, offene Roadmap.

## Status

- Discord-Server **Leuchtfeuer Community** angelegt (Kanaele fuer Willkommen, Showcase,
  Hilfe 3D-Druck, AI-Automatisierung, Updates, Mitmachen)
- Dauerhafte Einladung: https://discord.gg/GdrUZdpCje
- LangBot lokal eingerichtet (Dashboard `127.0.0.1:5300`) mit FreeLLMAPI-Anbindung
  (`auto`) und Wissensbasis `Leuchtfeuer Community FAQ` (4 Dokumente, Volltextsuche)
- Telegram-Bot live: [@LeuchtfeuerCommunityBot](https://t.me/LeuchtfeuerCommunityBot)
  (RAG-Wissensbasis, antwortet auf Deutsch)
- Discord-Bot **Leuchtfeuer Community Bot** live im Server (antwortet auf @mention,
  RAG-Wissensbasis, getestet in `#willkommen`)
- Plan/FAQ/Contributing in diesem Repo
- **RSI Live Digest**: automatisch erzeugter Fortschrittsbericht mit echten Loop-Metriken
  ([docs/RSI_LIVE.md](docs/RSI_LIVE.md), [docs/rsi_live.json](docs/rsi_live.json))
- **System & Anbindung**: [docs/RSI.md](docs/RSI.md) · **Systemuebersicht**: [docs/SYSTEMS.md](docs/SYSTEMS.md) · **Wachstumsplan**: [docs/COMMUNITY_GROWTH.md](docs/COMMUNITY_GROWTH.md)

## Mitmachen

- Issues mit `good first issue` oder `help wanted`
- Guides, FAQ-Antworten, Moderation, Design, Code oder Content beitragen
- Vorschlaege ueber GitHub Discussions/Issues

## Community -> RSI Loop

Ideen, Bugs und Wuensche aus Discord/Telegram/GitHub werden zu kleinen testbaren
Backlog-Aufgaben; Freiwillige testen neue Tools/Druckprofile und liefern
Rueckmeldung, die als Regressionstest oder Guide zurueckfliesst. Der
woechentliche [RSI Live Digest](docs/RSI_LIVE.md) macht Fortschritt und Engpaesse
transparent.

Details: [PLAN.md](PLAN.md), [CONTRIBUTING.md](CONTRIBUTING.md), [docs/RSI.md](docs/RSI.md) und [docs/COMMUNITY_GROWTH.md](docs/COMMUNITY_GROWTH.md).
