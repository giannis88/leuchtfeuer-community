# RSI-System & Community-Anbindung

Dieses Dokument beschreibt oeffentlich und ohne interne Zugangsdaten, wie der
Leuchtfeuer-RSI-Loop arbeitet und wie Community-Beitraege darin landen.

## Was ist RSI hier?

RSI = **Recursive Self-Improvement** im praktischen, ueberpruefbaren Sinn:

1. **Drain-Runden** waehlen eine Aufgabe (kuratierte Backlog-Aufgabe oder
   selbstgesteuerte Verbesserung), erzeugen einen Aenderungsvorschlag in einem
   isolierten Worktree und lassen Tests/Verifikation laufen.
2. **Gate**: Nur gepruefte Aenderungen werden uebernommen (`adopted`); Fehler
   werden verworfen oder als Erkenntnis gespeichert (`reverted`/`rejected`).
3. **Lernspeicher**: Fehlermuster und Ergebnisse landen in RSI-Memory und
   Hindsight-Hooks; Wiederholungsfehler werden erkannt und mit Tests/Regeln
   dauerhaft geschlossen.
4. **Betrieb**: Zwei parallele Lanes (A/B) mit Modell-Kaskade, sauberem
   Single-Writer-Guard, Browser-Isolation und automatischer Ueberwachung.

## Aktueller Stand (oeffentlich)

- Live-Digest: [RSI_LIVE.md](RSI_LIVE.md) (regelmaessig aktualisiert)
- Maschinenlesbar: [rsi_live.json](rsi_live.json)
- Offene Aufgaben-Ideen fuer die Community: GitHub Issues mit `help wanted` /
  `good first issue`; Ideen werden redaktionell geprueft und in Backlog-Aufgaben
  uebersetzt.

## Wie Community-Beitraege den Loop verbessern

- **Bedarf -> Aufgabe**: Fragen/Hilfewuensche aus Discord/Telegram/GitHub werden
  zu kleinen, testbaren Aufgaben (klarer Scope, Akzeptanzkriterien).
- **Testpilot:innen**: Neue 3D-Druck-Profile, Tools und AI-Automatisierungen
  werden von Freiwilligen getestet; Rueckmeldungen fliessen als Regressionstests
  oder Bugfix-Aufgaben zurueck.
- **Wissensbasis**: Guides und FAQ-Antworten werden im Community-Repo gepflegt
  und vom Community-Bot in Discord/Telegram beantwortet.
- **Transparenz**: Der Digest zeigt Fortschritt, Engpaesse und uebernommene
  Verbesserungen nachvollziehbar an.

## Grundsaetze

- Keine personenbezogenen Daten oder Zugangsdaten in Issues, Bots oder Digests.
- Keine unaufgeforderten DMs, kein Spam, kein automatisches Cross-Posting ohne
  Opt-in.
- KI-Unterstuetzung ist sichtbar; heikle Themen (Preise, Vertraege, Sicherheit)
  eskalieren an Menschen.
