# Leuchtfeuer Community FAQ

## Allgemein

**Was ist die Leuchtfeuer Community?**
Eine offene Community fuer Gleichgesinnte rund um 3D-Druck, Making, AI-Automatisierung und Leuchtfeuer-Inhalte. Wir teilen Wissen, helfen bei Problemen und starten gemeinsame Projekte.

**Wie kann ich mitmachen?**
Tritt dem Discord-Server bei: https://discord.gg/GdrUZdpCje
Stelle dich kurz in `#willkommen` vor und nutze `#showcase` fuer eigene Projekte.

**Welche Kanaele gibt es und wofuer?**
- `#willkommen`: Vorstellung und Community-Regeln
- `#showcase`: eigene Drucke, Bauprojekte, Tools und Ergebnisse
- `#hilfe-3d-druck`: Hilfe bei Slicing, Druckproblemen, Material und Konstruktion
- `#ai-automatisierung`: Agenten, Workflows, lokale Tools und Automatisierung
- `#updates`: Neuigkeiten, Videos und Meilensteine
- `#mitmachen`: Ideen, Umfragen, Aufgaben und Contribution

**Welche Regeln gelten?**
Respektvoll bleiben, keine Beleidigungen oder Diskriminierung, kein Spam, keine unaufgeforderten DMs, keine Secrets oder personenbezogenen Daten in Beitraegen, KI-Inhalte kennzeichnen.

## 3D-Druck

**Mein erster Druck haftet nicht auf dem Bett. Was pruefen?**
Bett reinigen (isopropanol), Bett auf 55-60 C fuer PLA, Duesentemperatur 200-220 C, ersten Layer langsam drucken, Z-Offset/Filament-Kalibrierung pruefen.

**PLA oder PETG?**
PLA ist fuer dekorative Teile, Prototypen und einfache Drucke ideal. PETG ist zaeher, etwas flexibler, temperaturbestaendiger und eignet sich fuer Funktionsteile, braucht aber hoehere Temperaturen und bessere Erste-Schicht-Kontrolle.

**Welche Schichthoehe soll ich waehlen?**
0,2 mm ist ein guter Standard fuer stabile Teile. 0,12-0,16 mm fuer feine Details. Sehr kleine Schichthoehen verlaengern die Druckzeit deutlich.

**Warum Gyroid statt Grid als Infill?**
Gyroid ist leiser, vermeidet das Rastern/Streifen vieler Grid-Muster, spart Material und verteilt Kraefte gut. Fuer ruhige Nachtrucke ist Gyroid die bessere Wahl.

**Wann brauche ich Stuetzen?**
Nur bei Ueberhaengen ueber etwa 50-60 Grad oder wenn der Drucker ohne Stuetze ins Leere faehrt. Bei Print-in-place-Teilen Supports ausschalten und Spalt ausreichend dimensionieren.

**Wie vermeide ich Stringing?**
Duesentemperatur leicht senken, Retraktion kalibrieren, trockenes Filament nutzen und bei PETG langsamer drucken.

**Was hilft gegen Warping?**
Bett reinigen, erste Schicht gut quetschen, Draft-Schutz oder geschlossenen Bauraum bei grossen Bauteilen nutzen, Kanten moderat kuehlen.

**Wie lagere ich Filament richtig?**
Trocken und luftgeschuetzt, mit Trockenmittel. Feuchtes PLA/PETG fuehrt zu Blasen, schlechter Haftung und Stringing; bei Bedarf mit Trockner oder Backofen-Loesung nach Herstellerangabe trocknen.

## AI und Automatisierung

**Was macht der Community-Bot?**
Er beantwortet Fragen aus unserer oeffentlichen Wissensbasis, verweist auf Guides und eskaliert heikle Faelle an Menschen. Er loest keine Bestellungen, Preise oder Vertraege autonom aus. Teste ihn auf Deutsch: https://t.me/LeuchtfeuerCommunityBot

**Darf ich sensible Daten in den Bot schreiben?**
Nein. Keine Passwoerter, Tokens, Adressen, Bestell- oder Zahlungsdaten. Fuer private Themen nutzen wir lokale Verarbeitung; oeffentliche FAQ-Kanaele bleiben anonym.

**Wie starte ich lokale Automatisierung?**
Kleine, verstaendliche Schritte: Aufgabe aufschreiben, manuellen Ablauf testen, dann einzelne Schritte automatisieren, immer mit Logging und Abbruchmoeglichkeit.

**Welche Tools sind hier sinnvoll?**
Open-Source-Tools mit klarer Lizenz und nachvollziehbaren Updates. Fuer Community-Bots nutzen wir LangBot; fuer Inhaltsverteilung das verteiler-Tool.

**Wie gehe ich mit KI-Fehlern um?**
KI-Ausgaben pruefen, Quellen verlangen, bei Recht/Steuer/Gesundheit Menschen fragen. Keine erfundenen Preise, Termine oder Zusagen akzeptieren.

## Community und Unterstuetzung

**Kostet die Community etwas?**
Nein. Kernfunktionen bleiben kostenlos. Spenden und Sponsoring finanzieren Hosting, Werkzeuge und Zeit fuer Moderation und Entwicklung.

**Wie kann ich helfen, ohne zu programmieren?**
Guides schreiben, Fragen beantworten, neue Mitglieder begleiten, Designs oder Ideen teilen, bei Moderation helfen, Inhalte testen.

**Wie kann ich Code oder Inhalte beitragen?**
Repository: https://github.com/giannis88/leuchtfeuer-community
Issues mit `good first issue` oder `help wanted` suchen, Fork/Branch anlegen, Aenderung mit Doku/Test einreichen.

**Wie werden Finanzen transparent gemacht?**
Einnahmen und Kosten werden oeffentlich dokumentiert. Geplant sind GitHub Sponsors, kleine wiederkehrende Beitraege und spaeter Foerderung/Open Collective.

**Kann ich eigene Projekte vorstellen?**
Ja, sehr gern in `#showcase`. Bitte keine Werbung ohne Bezug zur Community und keine unaufgeforderten DMs.
