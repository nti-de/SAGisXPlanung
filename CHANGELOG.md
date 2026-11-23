## Changelog

### [2.15.1] - 23.11.2026

#### Neue Funktionen

- Prüfung der Datenbankberechtigungen vor dem Datenbank-Upgrade (717b0d3a, 024066b9)
- Präsentationsobjekt und Symbol für Biosphärenreservate (4ca7dfc8)

#### Veränderungen

- Dokumentation zur Installation aus dem NTI Plugin-Repository (ece45b79)
- Anpassungen an die Sicherheitsprüfung des QGIS Plugin-Repositorys (519a26dc)
- Qt6-Kompatibilität bei verbleibenden Enum-Zugriffen (dff20e6a)

#### Fehlerbehebungen

- Sicherheitslücke beim Laden der Zellen von Nutzungsschablonen behoben (c84a6440)
- Logdatei blockiert nicht mehr das Löschen des Plugin-Ordners unter Windows (a6bd83d2)
- Gedrehte Beschriftungen von `XP_PTO` werden nicht mehr um 180° gedreht (1d412387)
- Symbol für `GeschuetzterLandschaftsBestandteil` korrigiert (4ca7dfc8)


### [2.15.0] - 14.10.2026

#### Veränderungen

- Neuer Style für `SO_Grenze` vom Typ VorgeschlageneGrundstücksgrenze (f5d59558)
- Style für `BP_Wegerecht` berücksichtigt auch interior rings (86f864d7)
- Explorer-Ansicht klappt bei aktiver Filterung automatisch alle Einträge auf (0e35be05)
- Funktion zum Auflösen von m:n-Beziehungen über Kontextmenü in Attributansicht (a6c6efa9)
- Verbesserte Performance beim Laden von TextAbschnitten (49ac4968)

#### Fehlerbehebungen

- Ausrichtung von Punktobjekten mit `drehwinkel` korrigiert (1e78083d)
- Korrektur der Einheit für MeasureType `Sound` (3122befd)
- Import-Fehler in `SO_Sonstiges` behoben; Undo/Redo-Schaltflächen in der Plan-Detailansicht wieder funktionsfähig (1ffc5eb1)
- fehlende Ausprägungen für `BP_WegerechtTypen` hinzugefügt (dab2a161)
- fehlende Objektklasse `BP_SchutzPflegeEntwicklungsMassnahme` hinzugefügt (748b340c)
- direkte Vor-Auswahl nach Import eines Plans korrigiert


### [2.14.3] - 06.10.2026
#### Neue Funktionen

- Plan in Zusammenzeichnung integrieren: Inhalte eines Quellplans vollständig in einen Zielplan übernehmen (3180ee2d)
- Neue Planwerk-Auswahl: Suche, Filter nach Planart, Sortierung und Favoriten (a4ef9897)
- QGIS Dark Mode-Unterstützung im default theme (7a708417)

#### Veränderungen

- Überarbeitung Styles für `BP_Immissionsschutz`, `BP_Freiflaeche`, `BP_AbstandsMass` und `BP_GebaeudeStellung` und generische Objekte (92118663)

#### Fehlerbehebungen

- `BP_KennzeichnungsFlaeche` ohne `zweckbestimmung` wird wieder korrekt dargestellt (1d474f64)
- Objektabfrage funktioniert auch bei aktiver Suche in der Planübersicht (e87dfd8e)
- Datenbankpasswörter mit Sonderzeichen werden URL-quoted (64bd296e)
- XPlanValidator-Validierung meldet Timeout-Fehler statt still zu scheitern (f537f41c)
- Validierungs-Check und Qt6-Fehler im Plan-Picker behoben (baceeea8)


### [2.14.2] - 06.07.2026
#### Veränderungen

- Neue Styles für BP_SchutzPflegeEntwicklungsFlaeche, BP_VerEntsorgung und FP_SchutzPflegeEntwicklung (8b679c8d)
- Neues Symbol für Regenwasser in Versorgungsflächen (d7a4a9b9)
- PPO-Konfiguration für Fußgängerbereich und weitere Verkehrsflächen ergänzt (f413780e)
- XPlanGML-Export verwendet standardmäßig CRLF-Zeilenumbrüche (7ef475cc)
- Style für BP_KennzeichnungsFlaeche überarbeitet (eaebd5ac)
- Neuer Style für BP_Immissionsschutz (eaebd5ac)
- Präsentationsobjekte können nun für alle Geometrietypen erstellt werden (a739ea18)

#### Fehlerbehebungen

- Doppelte XP_TextAbschnitte im XPlanGML-Export vermieden (0b29d17b)
- Erstellung neuer Nutzungsschablonen korrigiert (3a59a5c4)
- Defektes SVG für Fußgängerbereich behoben (f413780e)

### [2.14.1] - 23.06.2026
#### Neue Funktionen

- Filter in der Planübersicht nach Gemeinde (70b5dc4f)
- UI zur Konfiguration der Dateibenennung von XPlanGML-Export (aec771db)
- Optionale Geometrievalidierung über den XPlanValidator (9e2ead01)

#### Veränderungen

- Architektur des Einstellungsdialogs modularisiert und für zukünftige Erweiterungen optimiert (1ed65eaa)
- UX beim Einrichten der Datenbank verbessert; bessere Validierung (2f6d8a12)
- Kleinere Verbesserung der Suchergebnisse in der Planübersicht (7d2a5da1)

#### Fehlerbehebungen

- Rekursion beim Löschen von Objekten aus dem Objektbaum behoben (abd92970)
- Formular zum Hinzufügen von Relationen auf abstrakte Typen korrigiert (3771658d)
- Fehlerhafte Enum-Ausprägung korrigiert (62b6d2ca)
- Konfiguration für `nutzungsform` in PPO korrigiert (10af20b3)
- Problem im Release mit Python-Packages behoben (6e4dc623)

### [2.14.0] - 19.05.2026
#### Neue Funktionen

- Unterstützung für über 40 weitere Objektklassen aus dem XPlanung-Datenmodell
- Filterfunktion beim Zuweisen von Textabschnitten
- Funktion zum Löschen von XPlan-Objekten über das native QGIS-Werkzeug "Ausgewähltes Löschen"
- Optionale Einstellung zum automatischen Öffnen der SAGis-Attributansicht anstatt des QGIS-Objektformular bei Objektabfrage

#### Veränderungen

- diverse Stilverbesserungen (SO_Straßenverkehr, BP_Wegerecht, FP_KeineZentrAbwasserBeseitigungFlaeche, ...)
- UI-Verbesserungen für die Auswahl von abhängigen Objekten in m:n-Beziehungen (bspw. bei Auswahl von TextAbschnitten) (84160401)

#### Fehlerbehebungen

- Korrektur der Kardinalität des Attributs `zweckbestimmung` auf diversen Objektklassen in XPlan-Version 5.3 (d927c233)
- fehlende Information `nordwinkel` zur Rotation von Punktsymbolen hinzugefügt (f5c0a71d)
- fehlendes Codelist-Attribut auf Objektklasse `BP_BaugebietsTeilFlaeche` hinzugefügt (46ae48c2)
- fehlerhaftes Speichern der Export-Optionen aus den Einstellungen korrigiert (3678a9fa)

### [2.13.3] - 28.04.2026

#### Veränderungen

- Layer werden automatisch als multi-part konfiguriert, sodass QGIS-Werkzeuge für Multi-Geometrien funktionieren (1fd7622c)
- Planauswahl behällt Auswahl des zuletzt bearbeiteten Plans (e36ba23c)
- Beim Öffnen von QGIS-Projekte mit XPlan-Daten wird automatisch der Plan im Arbeitsbereich geöffnet (e36ba23c)
- verbesserte Status-Beschreibung des GML-Import (60e49723)

#### Fehlerbehebungen

- Button in Mehrfach-Bearbeitung funktioniert nicht (c6c350f8)
- Style für `SO_Strassenverkehr` mit besonderer Zweckbestimmung (b9272150)
- Suche in Attributansicht funktioniert nicht bei Qt-Versionen > 5.12 (15948e06)
- Fehler beim Löschen von Plänen mit `hatGenerAttribut`-relation (0b40e2d4)
- Fehler beim GML-Import von Plänen mit Mehrfachbelegung im Attribut `refTextInhalt` (131258f5, ea0f3a15)
- Korrektur des Stils SO_Denkmalschutzrecht (ecf28291)


### [2.13.2] - 08.04.2026

#### Neue Funktionen

- Hinzufügen einer Funktion zum automatischen Generieren des Geltungsbereichs aus Zusammenschluss aller Flächenschluss-Objekte (50d44bb6)

#### Fehlerbehebungen

- Attribut `hoehenbezug` in `XP_Hoehenangabe` sollte optional sein (03d677e0)
- kritischer Fehler in Datenbankrevision behoben, der das Anlegen des Datenbankschemas in Version 2.13.x bisher verhindert hat (2fc61d5b)

### [2.13.1] - 19.03.2026

#### Veränderungen

- verbesserter Stil für Wasserwirtschaftsflächen (ff9a9f6a)
- Redesign der Geometrievaldierung (f6166bae)

#### Fehlerbehebungen

- Fehler in SQL-Migration bei Null-Werten in `zweckbestimmung`-Attribut `FP_Gruen` (9266e796)
- fehlerhaftes Verhalten, wobei das Löschen von Plänen aus der DB nicht alle Externen referenzen entfernt (5595b418) 

#### Weiteres

- Entfernen von SQLAlchemy-Abfragen im alten 1.x Stil; reduziert Warnungen im MessageLog (87cc95d2)

### [2.13.0] - 10.03.2026

#### Neue Funktionen

- neue Stile und Symbole:
  - Denkmalschutz, Fußweg/Radweg, Freibad/Badeplatz, Sondergebiet (Militär), Wasserwirtschaft (Überschwemmungsgebiet, Regen-/Hochwasserrückhaltebecken)
- Funktion zum Löschen von Objekten aus der Attributansicht (Kontextmenü)
- Erfassung von generischen Attributen
- Umsetzung fehlender Objekttypen:
  - FP_Nutzungsbeschraenkung (3e8f21a7)
  - BP_WasserwirtschaftsFlaeche (e578cd22)
  - FP_FlaecheOhneDarstellung (b2ec6f25)

#### Veränderungen

- Anpassung des Menü zum Anlegen von Datenobjekten
  - neue Gruppierung nach Basisklasse
- Verbesserung des Layouts und Angleichung von Abständen zwischen UI-Elementen (2f4cc892, ad9183ac)

#### Fehlerbehebungen

- Fehler in Plan-Übersicht bei Sortierung wenn Spalte `id` ausgeblendet ist (7f6d54d3)
- fehlerhafter Datentyp im Attribut `bezugshoehe` (e414e41e)
- Fehler beim Laden von Stilen aus externen QML-Dateien (2a2d9a5a)
- Korrektur der Darstellungsrichtung im Stil `BP_BauGrenze` (420e2e2a)
- Reaktivierung des Civil3d-Imports (2f4cc892)
- Fehler beim Löschen von `XP_TextAbschnitt`-Objekten (4ffec656)
- fehlendes Eingabeelement für Liste von Zahlen (`int[0..*]`) (9ed51048)
- Fehler beim Speichern von Attributen mit Wert `0` (9ed51048)
- Fehler beim Speichern nachdem die Datenvalidierung einen Fehler markiert hat (5331f107)
- Fehler beim GML-Import mit Default-Namespaces (ebd94ef0)
- Korrektur der Multiplizität im Attribut `zweckbestimmung` der Objektklasse `FP_Gruen` (bbd5e675)
- Duplikate in der DB beim Import von Objekten vom Typ `XP_GesetzlicheGrundlage` (68eb1a75)

#### Weiteres

- Unterstützung für Qt6-basierende QGIS Builds (QGIS 4)
- Migration zu SQLAlchemy 2.0

### [2.12.2] - 19.01.2026

#### Neue Funktionen

- Navigation in Attributansicht (1025c5c3)
- Neue QGIS-Aktion zum Öffnen der XPlan-Ansicht aus der QGIS-Attributtabelle (bcd9ed92)

#### Weiteres

- Support für veraltete QGIS-Version entfernt (99964799)
- Anpassung Plugin-Bereitstellung Ubuntu >= 23.04 (173457c4)
- Angleichung der Layout-Abstände (ef80498e)

### [2.12.1] - 15.01.2026

#### Fehlerbehebungen

- Fehler beim Laden von XPlan-Layern bestehender Projekte (9403c89f)
- Fehlende Aktualisierung von externen Referenzen bei Anpassung der Dateiquelle (999c69cd)

### [2.12.0] - 09.01.2026

#### Neue Funktionen

- Anbindung der XPlanung24-API zum Austausch von Plänen zwischen [XPlanung24](https://www.xplanung24.de/) und SAGis XPlanung
- Anzeige georeferenzierter Rasterdateien (PlanMitGeoreferenz) bestehend aus PNG und externen World File (.pgw)

#### Veränderungen

- Überarbeitung der Attributansicht (Anzeige von Objektrelationen, Links zu verbundenen Objekten,
  bessere Such- und Filtermöglichkeiten)
- Verbesserter Dialog beim Zuweisen existierender Objekte aus der Datenbank
- Anzeige der GML-ID jedes XPlan-Objekts auch in der Attribut-tabelle (8f373717)
- Fehlermeldung/Abbruch des Imports bei fehlenden Codelisten-Werten zu Warnung abgestuft (e9d8c358)

#### Fehlerbehebungen

- Fehler beim Löschen von XP_TextAbschnitt-Objekten behoben (6b065ca6)
- Fehler beim Synchronisieren von Geometrieänderung in den XPlan-Layern behoben (0cb692c0)

### [2.11.1] - 08.12.2025

#### Fehlerbehebungen

- Ändern komplexer Attribute in der Attribut-Ansicht (da18289e)
- Fehler bei Plananzeige, wenn Attribut `art` in `XP_PTO`-Objekten unbelegt ist (d758bd92)
- Hinzufügen/Korrektur weiterer Stildefinitionen (477cd53c, 9ccf2945)

### [2.11.0] - 10.11.2025

#### Veränderungen

- verbesserte Sortierung der Liste alle Planwerke
- schnelleres Laden der Pläne bei Anzeige auf der Karte

#### Fehlerbehebungen

- Fehler bei Kartenanzeige durch ungültige Objekte vom Typ `XP_Nutzungsschablone` (6099360b)
- GML-Import bei gebrochenen Zahlen in Winkelangaben (221209a2)
- Mehrfachauswahl im Attribut `planArt` (221209a2)
- diverse Fehler bei `XP_Bereich`-Objekten ohne Geometrie korrigiert (0bc1e5be)
- fehlende Nutzungsschablonen beim Laden von Projekten (c99a0318) 

### [2.10.0] - 08.09.2025

#### Neue Funktionen

- Unterstützung für gebundene Präsentationsobjekte
- Erfassung von objektbasierten textlichen Festsetzungen

#### Veränderungen

- verbesserte Stilisierungen mehrerer Objektklassen
- Darstellung von Staffelgeschossen in Nutzungsschablone (e9e4609e)
- verbesserte Anzeige der Nutzungsschablone bei Nutzung des Attributs `relativerHoehenbezug`(e9e4609e)

#### Fehlerbehebungen

- Breite der Auswahllisten bei langen Einträgen verbessert (9e84d8ba)
- Fehler im Datenmodell in Relation `versionSonstRechtsgrundlage` (cd5a52c1)
- falsche Anzahl Objekte beim GML-Import-Zähler (c99a0318) 


### [2.9.5] - 19.08.2025

#### Neue Funktionen

- Zoom/Aufleuchten von XPlan-Objekten aus Bearbeitungsansicht (24e693ee)

#### Fehlerbehebungen

- Auswahl von Bundesland `BW` korrigiert (c5f3b64f)
- Darstellung von regelbasierten/kategorisierten Symbolen in Einstellungen (f14c2d5c)

### [2.9.4] - 01.07.2025

#### Fehlerbehebungen

- GML-Import aus Dateien mit Kommentaren (4918d4e4)
- Überschneidung die keine Polygone ergeben werden ignoriert (d395bf89)
- Toleranz bei Geometrievalidierung (0d9d046c, fb4fab88)
- Rechtsstand-Attribut sollte optional sein (bd3148b1)

### [2.9.3] - 17.06.2025

#### Fehlerbehebungen

- Fehler in Validierung des Polygon-Umlaufsinns korrigiert (24e693ee)

### [2.9.2] - 11.06.2025

#### Neue Funktionen

- Überprüfung und Warnung bei abweichender XPlan-Version beim XPlanGML-Import (24e693ee)

#### Fehlerbehebungen

- Fehler im Fortschrittsindikator beim XPlanGML-Import (726073ff)
- falsche Pflichtattribute in Klasse `SO_SchutzgebietWasserrecht` (a1c03a95)
- Fehler bei Anzeige der Validierungshinweise beim Hinzufügen neuer Objekte (f5c673de)
- Autoflush-Fehler bei XPlanGML-Import (1f4e885b)
- Verfügbarkeit der Klasse `SO_SchutzgebietNaturschutzrecht` in falscher XPlan-Version (e0c2087f)

### [2.9.1] - 14.04.2025

#### Fehlerbehebungen

- Fehler beim Löschen von XPlan-Objekten, die in einem Layer mit aktive Bearbeitungsmodus liegen (6b36c283)
- Fehler beim Öffnen des Dialogs zum Planwerk erfassen (bc2f88e1)

### [2.9.0] - 24.03.2025

#### Neue Funktionen

- Unterstützung für neues Schema Landschaftsplan in XPlan-Version 6.0

#### Veränderungen

- verbesserte Validierungshinweise beim Ausführen der Geometrievalidierung 
  - bessere Meldungen zur Unterscheidung von Geometriefehlern und internen Fehler
  - neue Fehlerbedingungen zum Angleich mit XPlan-Validator der XLeitstelle
  - vereinfachte Navigation zur Fehlermeldung auf der Karte

#### Fehlerbehebungen

- fehlendes Eingabeelement für Attribute mit CharacterString 0..* -Definition
- Fehler beim Abrufen der GDI-DE Codelisten, wenn einzelne Codelisten nicht erreichbar sind (396a50f2)
- Anzeigefehler des Hauptdialogs auf Linux-Systemen (dc7ca87d)
- Fehler beim GML-Import von Codelisten-Werten, mit abweichenden Angaben von GDI-DE Definition (ece8a5e0)
- Fehler beim GML-Import von DataType-Objekten mit Codelist-Attribut (f6be5024)
- Fehler beim GML-Import von Attributen mit mehrfacher Textbelegung (e0fb5618)
- Fehler beim Export von Präsentationsobjekten (e63c902d)

### [2.8.1] - 14.01.2025

#### Fehlerbehebungen

- Fehler bei Datenbank-Erstellung (bced22bf)

### [2.8.0] - 14.01.2025

#### Neue Funktionen

- Suche/Filteroptionen bei Auswahl der XPlan-Objektklasse
- verschiedene neue Objektklassen
- Möglichkeit zum Zuweisen von Datenobjekten im Attributformular

#### Veränderungen

- verbesserte Validierungshinweise beim Anlgen neuer Objekte
- neue Constraint, der das Speichern von GeometryCollection blockiert (051e9ca7)

#### Fehlerbehebungen

- Verfügbarkeiten von Objektklassen in falschen XPlan-Versionen korrigiert (268af81e, 0e383276, 098b2f5a)
- Fehler beim Bearbeiten des Rechtscharakter-Attributs (06704874)
- fehlerhafte Bezeichnung in Überschrift der Attribut-Dialoge (c8e0e29a)
- Fehler bei dem Codelist-Attribute fälschlicherweise Pflichtattribute waren (10c60fd3)
- Export von Codelisten-Werten (61062148)

### [2.7.1] - 25.11.2024

#### Veränderungen

- neues Verzeichnis für Benutzerstile im QML-Format (b54dbe8e)
- Aktualisieren einzelner Einträge in den Darstellungs-Einstellungen (af871904)
- verbesserte Stile und Symbole, bspw. Objektklassen `BP/FP_VerEntsorgung`, `FP_Kennzeichnung`, `SO_Denkmalschutzrecht`, `FP_Gemeinbedarf`


### [2.7.0] - 21.10.2024

#### Veränderungen

- Verbesserte Funktionalität der Nutzungschablone
  - erweiterte Auswahl von Darstellungsoptionen
  - verbesserte Symbolisierung nach PlanZV 
  - automatisches Aktualisieren der Darstellung bei Attributänderungen
- bessere Warnungen bei nicht-kritischen Fehlern beim XPlanGML-Import (bfaacd93)

#### Fehlerbehebungen

- Fehler beim Import bestimmter Rechtscharakter-Werten in der XPlanung-Version 6.0  (bfaacd93)
- fehlerhafter Not-Null Constraint auf Spalte `nutzungsform` in Objektklasse `SO_Strassenverkehr` (d4295951)
- fehlende Darstellungsregeln für Bauflächen, falls nur Attribut `besondereArtDerBaulNutzung` belegt ist (64c470e9)


### [2.6.3] - 17.09.2024

#### Veränderungen

- verbesserte Ladezeiten beim Abfragen von Sachdaten und Starten der Mehrfachbearbeitung (c746eb00)
- verbesserte Default-Layerreihenfolge auch in Community-Edition

### [2.6.2] - 11.09.2024

#### Neue Funktionen

- Funktion zur Mehrfachbearbeitung von XPlan-Objekten

#### Veränderungen

- verbesserte Standard-Darstellungsreihenfolge bei Anzeige eines Plans auf der Karte
- standardmäßige Darstellung von SVG-Symbolen auf Punktobjekten im FNP

#### Fehlerbehebungen

- manuelle Anpassung einzelner Symbolgrößen korrigert (f9621fe0)
- fehlerhafte Anzeige des Planwerk-Fensters beim Weschsel zwischen Plänen (d4295951)

### [2.6.1] - 15.08.2024

#### Neue Funktionen

- Funktion zum Abbrechen des XPlanGML-Import

#### Fehlerbehebungen

- [ce] fehlendes Icon hinzugefügt (ae3c6db5)
- mehrere Probleme bei der Synchronisation der XPlan-Daten mit der Attributtabelle behoben:
  - Feldwerte mit Enum-Werten, statt Namen werden korrekt angezeigt (481be71f)
  - Änderungen von Enum-Attributen werden korrekt mit der Spalte in der Attributtabelle synchornisiert (b8054be7)
  - fehlerhafte Anzeige von Array-Attributen mit Enum-Werten korrigiert (3b02cb3a)


### [2.6.0] - 07.08.2024

#### Neue Funktionen

- Option zur Nutzung von PostgreSQL Service Configuration Files für die Datenbankverbindung
- Objektklassen für FNP: `FP_Aufschüttung`, `FP_Abgrabung`, `FP_Kennzeichnung`, `FP_SchutzPflegeEntwicklung`

#### Veränderungen

- verbesserte Linienstilisierungen für Straßenbahn und Versorgungsleitungen
- Präsentation aller XPlan-Attribute in der QGIS-Attributtabelle
- automatisches Update der Layer-Attribute nach Änderungen im XPlan-Dialog

### [2.5.5] - 22.07.2024

#### Veränderungen

- verbesserte Ladezeiten beim Aufbau des Objektbaums (988eb0e0)
- verbesserte Performacnce bei Auswahl von Objekten über Abfrage-Editor (560ba5e6)
- Attribut `besondereArtDerBaulNutzung` ist nun optional (df63d6d9)

#### Fehlerbehebungen

- Bearbeiten von Geometrien von Objekten, die abgeleitet von SO_Objekt sind (d5b5445a)
- Fehler beim Erstellen einer neuen Datenbank durch falschen Dateinamen (c8f2932a)
- Button-Navigation beim Zuweisen von Planinhalten nach Auswahl mit Abfrage-Editor (62108c8e)

### [2.5.4] - 08.07.2024

#### Veränderungen

- verbesserte Layer-Auswahl beim Konfigurieren von Planinhalten (5a8f9a62)
- verbessertes initiales Laden des Objektbaum (Thread-Safety)

#### Fehlerbehebungen

- Kompatibilität mit Python 3.12 (ab QGIS 3.34.6):
  - Öffnen der Sachdatendialoge für Objektklassen mit Symbol und Nutzungschablone (58fa49f8, fb58baba)
  - Fehlende Stylesheet-Stilisierung der Dialoge (29eb6897)
- Fehler beim import von XPlanGML mit top-level namespace Elementen (fb603a60)
- Geometriebereinigung: Fehler bei der Darstellung von Liniengeomtrien durch veränderte Stützpunktreihenfolge (d8108f56)
- fehlende Fehlermeldung beim Speichern von ungültigen Geomtrien (17f3d1c3)

### [2.5.3] - 17.06.2024

#### Veränderungen

- verbessertes Eingabe-Widget für Zahlenwerte und Geometrien (84e5e10c)
- Layerauswahl wird nach Bestätigen des Konfigurationsdialog aufgehoben (fd1efb0e)

#### Fehlerbehebungen

- mehrfaches Auftreten des "Bereich"-Layers beim Refresh eins Plans (55645d89)
- doppeltes Speichern von Datenobjekten und anschließendes Auftreten eines leeren Dialog-Fensters behoben (5ddef917)
- Datenbank-Upgrade scheitert nicht mehr durch Anlegen eines fehlenden Foreign-Key-Constraint (1b8f0a6e)

### [2.5.2] - 05.06.2024

#### Veränderungen

- Kompatibilität mit Python 3.12 (ab QGIS 3.34.6)
- Anpassungen für Plugin-Repository Validierung

#### Fehlerbehebungen

- fehlerhaftes Laden von Python-Modulen vor dem Dependency-Check


### [2.5.1] - 22.05.2024

#### Veränderungen

- Anpassungen zur Nutzung mit Python 3.12 (ab QGIS 3.34.6)
- verbesserte Package-Verifizierung beim Starten des Plugins

#### Fehlerbehebungen

- Nutzungsschablonen werden mit Plan-Gruppe korrekt ausgeblendet (17fd4cee, b77f36c9)
- Objekteigenschaften von Präsentationsobjekten nach Neuladen eines Plans (29310c48)

### [2.5.0] - 22.05.2024

#### Neue Funktionen

- Neuer Dialog zur Übersicht der gespeicherten Pläne
- Excel-Import für Sachdaten der Objektklassen XP/BP/FP/RP/LP_Plan
- Funktion zum Upgrade des Datenbankschemas nach Plugin-Aktualisierung
- Neue Objektklasse `BP_UeberbaubareGrundstuecksFlaeche`

#### Veränderungen

- Verbesserte Geometrieauswahl bei Layern mit vielen Features (8b83295b)

### [2.4.0] - 15.04.2024

#### Neue Funktionen

- Neue Objektklassen: 
  - `BP_KennzeichnungsFlaeche`, `FP_VerEntsorgung`
  
#### Veränderungen

- Überarbeitung der Geometreievalidierung: Verbesserte Fehlermeldungen, Tooltips, Thread-Safety
- Ausblenden von Objektklassen, die nicht zur gewählten XPlanGML-Version passen

#### Fehlerbehebungen

- Fehler in Datenbank-Revision bzgl. UUID in sqlalchemy (6c797b1b)
- Import von Boolean-Werten aus XPlanGML korrigiert (8208375c)
- Fehler beim Wechseln des Plantyps im 'Planinhalte konfigurieren'-Dialog behoben (b365e72f)


### [2.3.0] - 19.03.2024

#### Neue Funktionen

- Neue Objektklassen: 
  - `BP_NebenanlagenFlaeche`, `SO_Luftverkehrsrecht`, `XP_VerbundenerPlan`, `BP_GenerischesObjekt`, `FP_GenerischesObjekt`, `BP_Immissionsschutz`, `BP_AbgrabungsFlaeche`, `BP_AufschuettungsFlaeche`, `SO_SonstigesRecht`
- Automatische Geometriekorrektur beim Speichern von Objekten in der Datenbank: 
  - Anpassung des Umlaufsinns von Polygon-Stützpunkten auf CCW 
  - Entfernung doppelter Stützpunkte 
- Neue Funktion zum Überprüfen der Datenbank-Verbindung in den Einstellungen
- Warnung vor dem Überschreiben der Vollversion durch eine Installation aus dem QGIS-Plugin Repository

#### Veränderungen

- Verbesserte Darstellungsstile
  - `BP_SchutzPflegeEntwicklungsFlaeche`: Korrekte Orientierung der T-Symbole, bessere Schriftart (7a9df5c0, 630649dd)
  - `SO_Denkmalschutzrecht` (51557b7c)
- Erfassung neuer Planinhalte aus Geometrien mit Z-Dimension (3D) möglich (c8bef963)
- Dialog zur Zuordnung der XPlan-Objektklasse zeigt nur noch zum Geometrietyp passende Objekte

#### Fehlerbehebungen

- Fehler beim Erfassen von XPlan-Objekten aus Layern mit mehr als 100 Features behoben (64aa3aa1)
- GML-Export mit Codelisten-Werten korrigiert (8a86dc75)
- keine doppelten Einträge in der Stilkonfiguration bei mehrfachem Aufruf der Einstellungen mehr (5f56b885)
- Fehlerhafte Anzeige von Planinhalten auf der Karte in Kombination mit einfacher Erfassungstiefe behoben (19e4a6e2)

### [2.2.2] - 05.01.2024

#### Neue Funktionen

- Benutzerdefinierte Symbolisierung und Darstellungsreihenfolge für XPlanung-Objekte (Vollversion)
  - Neuer Einstellungsdialog zur Anpassung der Symbolisierung
  - Import/Export der Darstellungskonfiguration

#### Veränderungen

- Doppelte Stützpunkte werden beim Civil-Import automatisch entfernt (57af1da0)
- verbesserte Stilisierung für `BP_Plan`, `BP_Wegerecht`, `SO_Denkmalsschutz`, `BP_SchutzPflegeEntwicklungsFlaeche` (017e2268)
- Domainwechsel zu nti-group.com (85c1e027)

#### Fehlerbehebungen

- Endlossschleife von Warnungsdialogen beim ersten Start der Anwendung behoben (9dc1e21d)
- Fehler beim Speichern von Objekten vom Typ XP_SpezExterneReferenz im Attribut refScan von XP_Bereich behoben (375a23f8, b1fd27ed)
- Korrektur des Civil-Imports bei mehreren XP_Bereich-Instanzen (70d905b0)
- SQL-Offline Revisionen zwischen Versionen 1.10 und 2.0 korrigiert (4864341f, ce9d8474)
- Fehler beim Export von Objekten des Typs `XP_GesetzlicheGrundlage` behoben (04e66bce)

### [2.2.1] - 02.10.2023

#### Veränderungen

- unbekannte Codelist-Werte werden nicht mehr in der Datenbank gespeichert (edcb6368)

#### Fehlerbehebungen

- Attribute abfragen bei Sortierung des Objektbaums nach Kategorie korrigiert (cfb9e064)
- fehlende Stilisierung für `BP_Wegerecht` hinzugefügt (a4739409)
- Dialog zum Hinzufügen von Planinhalten erscheint korrekt, wenn ein Landschaftsplan gewählt ist (b2e01840)
- Download von Codelisten aus der GDI Registry korrigiert (8e1779cc)
- fehlerhafte Anzeige von Attributen mit Boolean oder Enum-List Datentyp beim Bearbeiten eines Plans (189c666a)
- Fehler der Vorwärts/Zurück-Funktion nach Änderung von Attributen mit Enum-List Datentyp behoben (49e70202)

### [2.2.0] - 29.08.2023

#### Neue Funktionen

- Funktion zum Zurücksetzen der Geometrievaldierung
- Unterstützung von Codelist-Attributen:
  - Möglichkeit zum Herunterladen von Werten einiger XPlanung-Codelisten aus der GDI-DE Registry
- Neue Objektklassen: 
  - `XP_Hoehenangabe`, `BP_NutzungsartenGrenze`, `BP_BereichOhneEinAusfahrtTypen`, `BP_EinfahrtPunkt`

#### Veränderungen

- Ausblenden von Attributen betrifft nun auch die Dialoge zum Bearbeiten von Atrributen (vormals nur bei Erfassung neuer Planinhalte) (a69cde81)

#### Fehlerbehebungen

- Fehler behoben, bei dem das Speichern von Planinhalten keine Änderung im Objektbaum verursachte (580723e4)
- fehlerhafter GML-Export des Attributs `rechtscharakter` in der Version 5.3 korrigiert (6a0e1e7b)
- Bearbeiten von Plänen mit `BP_VeraenderungssperreDaten` möglich (24dab1e5)

### [2.1.1] - 16.08.2023

#### Fehlerbehebungen

- Speichern von Objekten mit Angabe des Attributs `rechtscharakter` korrigiert

### [2.1.0] - 01.08.2023

#### Neue Funktionen

- Funktion zum "Rückgängig machen" von Attribut-Änderungen und Löschen einzelner Planinhalte
- Überprüfung und Installation aller Python-Abhängigkeiten bei Start der Anwendung
- Funktion zum Anlegen einer XPlanung-Datenbank aus der Anwendung

- [internal] Backport-System zur parallelen Entwicklung verschiedener Versionsstände

#### Veränderungen

- Allgemeine Überarbeitung des Einstellungsdialog: bessere Strukturierung
- Verschieben von Präsentationsobjekte kann abgebrochen werden (3474b5d7)
- neue Tooltips für XPlan-Attribute der XPlanung-Version 6.0 (3dd603af)
- [refactor] Finden von zusammengehörigen Planinhalten (83e7c43f)
- [refactor] Aktualisieren des Objekt-Exploreres nach Erstellen des Flächenschluss lädt auschließlich veränderte Objekte neu (b1ebff3d)

#### Fehlerbehebungen

- fehlerhafter Aufruf des Civil3D-Imports durch Menüeintrag korrigiert (9213a4d0)
- Objektklassen, die nicht zur gewählten XPlanung-Version passen, werden nicht mehr exportiert (cc103025)
- fehlende Umsetzung des CR-039 im BPlan-Schema für XPlanung 6.0 (d352a4cb, 853bd728)
- fehlende Anzeige von Tooltips für XPlan-Attribute (82c53d7c)
- GML Import bricht nicht mehr bei leeren Tags ab, sondern ignoriert diese (da0884d1)
- GML Import von Nutzungsschablonen mit 2 oder 4 Zeilen (bd393433)
- fehlerhafte SQL-Revision in 2.0.0: Commit nötig nach Enum-Veränderungen (51c48377)

### [2.0.0] - 29.06.2023

#### Neue Funktionen

- Abbildung des Objektmodells in der XPlanung-Version 6
- Import/Export von XPlanGML 6.0


- Mehrfachauswahl zum Löschen von Objekten im Objektbaum (8a3d2112)
- Fortschrittsindikator beim Import von XPlanGML-Dateien (65cf9b2e)

#### Veränderungen

- Geometrievalidierung funktioniert mit Curved-Geometries (d10e0869)
- Performance-Verbesserungen der Geometrievalidierung (d10e0869)
- Kleine Performace-Verbesserungen beim Import von XPlanGML-Dateien (3eff74ba)

#### Fehlerbehebungen

- Datenbankinhalte werden beim ersten Start der Anwendung korrekt angezeigt (99b93aec)
- Import funktioniert auch, wenn Attribut `srsName` nicht auf dem äußerten Elememt vorliegt (8438b4e6)
- Multiplizität des Attributs `zweckbestimmung` der Klasse `FP_Gemeinbedarf` korrigiert (18417f4b)
- Korrektur der Werte `AnlageBundLand` und `BetriebOeffentlZweckbestimmung` der Enumklasse `XP_ZweckbestimmungGemeinbedarf` (0dff22e9)

### [1.10.2] - 12.05.2023

#### Veränderungen

- Datenmodell unterstützt das Speichern und Anzeigen von Objekten mit unterschiedlicher Geometriedimension (c6c7a721)
- Auswahllisten zur Bauweise und Bebaungsart sind nicht mehr Pflichtattribute (b77a2cd0)
- Zwischenspeichern des zuletzt genutzten Ordners beim Exportieren (76068599)
- Verbesserung der Fehlermeldungen beim Prüfen der Konformitätsbedingungen von Baugebieten (51403247)
- Umbennung des Basisverzeichnis und Python-Moduls in `SAGisXPlanung` (44b0cc0e)


- [Installer] Installationsprogramm lädt alle Abhängigkeiten aus lokalen Paketen (eff32a66)
- [Installer] Installationsprogramm prüft, ob Pythons Paketmanager installiert ist (05e6a10c)

#### Fehlerbehebungen

- Import von XPlanGML mit Objekten vom Typ `XP_SPEMassnahmenDaten` produziert keine Fehlermeldung mehr (287cf661)
- Fehler behoben, durch den bestimmte Attributwerte nicht gelöscht werden konnten (8da7221a)
- Crash bei Anzeige von Objekten des Typs `SO_Denkmalschutzrecht` unter QGIS >= 3.24 (7a9d3acf)
- fehlendes Kontextmenü im Objektbaum für Klasse `BP_SchutzPflegeEntwicklung` (c50961c9)
- fehlende Attributformulare für Datenobjekte (0b461799)
- fehlende Möglichkeit zur Dialog-Konfiguration für Klassen `XP_Bereich` und `XP_Objekt` (510011b2)

### [1.10.1] - 13.04.2023

#### Veränderungen

- Geometrievalidierung funktioniert mit Curved-Geometries (d10e0869)
- Performance-Verbesserungen der Geometrievalidierung (d10e0869)

#### Fehlerbehebungen

- fehlendes Attribut `flaechenschluss` bei Objektklassen, die von *P_Flaechenschlussobjekt abgeleitet sind (c353674f)
- Fehler bei der Anzeige von Geometriefehlern behoben, wenn es sich um eine Multi-Geometrie handelt (2ef3fa02)
- Auswahl der korrekten Seite im Einstellungs-Dialog (bdf6d65f)

### [1.10.0] - 28.03.2023

#### Neue Funktionen

- Unterstützung für Geometrien nach SQL/MM Spatial Part 3 (Curved Geometries)
  - benötigt mindestens GDAL 3.6.3
- Einstellungen zur Konfiguration der Sachdatendialoge:
  - Ausblenden von irrelevanten XPlanung-Attributen
- Überarbeitung des Dialogs zum Konfigurieren der Planinhalte:
  - Konfigurieren mehrerer gleicher Planinhalte in einem Schritt möglich
  - Auswahl von Geometrien über QGIS-Abfrageausdrücke
- neuer Dialog zum nachträglichen Bearbeiten der Sachdaten eines Plans
  - Zuweisung eines neuen Geltungsbereichs aus einem Layer möglich

#### Veränderungen

- Nutzung des GML-Drivers von OGR/GDAL, anstatt der GML-API von QGIS 
- Nutzung des Geometriemodells von GDAL anstatt shapely zur flexiblen Unterstützung verschiedenster Geomtrietypen
- Geometrien von neu angelegten Planinhalten werden nicht mehr segmentiert (f01ab139)
- Neue Menüeinträge in der SAGis-Menüleiste zum schnelleren Abruf der Verarbeitungswerkzeuge (3fd2a47f)
- Installationsprogramm erzwingt Installation von sqlalchemy in der Version 1.4
- Import-Button bleibt deaktviert, solange keine Datei angegeben ist
- bessere Bezeichnung des Tabellenkopfes beim Bearbeiten von Attributen

#### Fehlerbehebungen

- fehlerhaftes Layout in den Sachdaten-dialogen behoben (98a353df)
- Fehler behoben, bei dem ein Planwerk aus Civil3D nicht importiert werden konnte, wenn sich noch kein Plan in der Datenbank befindet (c10916b0)
- keine Fehlermeldung mehr, wenn SAGis XPlanung vor den internen QGIS-Plugins geladen wurde (31f8dae3)
- Fehler beim Import von XPlanGML-Dokumenten mit fehlenden `xlink`-Verweisen behoben (31195ced)
- Installationsprogramm öffnet nun auch QGIS-LTR nach der Installation von SAGis XPlanung (628c63d6)

### [1.9.0] - 06.01.2023

#### Neue Funktionen

- Neues Verarbeitungswerkzeug zum Importieren von BPlan-Daten aus Civil3D

#### Veränderungen

- API für gemeinsame Menüs und Toolbars aller SAGis-Lösungen im QGIS (a288dd47)
- Überarbeitung der Funktionen zum Annotatieren von Planwerken (v2):
  - neuer Dialog zum Anlegen und Konfigurieren von Annotationen (0c2f5789)
  - Präsentationsobjekte werden nun einem bestimmten Planinhalt zugeordnet (nicht mehr dem gesamten Plan)
  - neue Präsentationsobjekte erscheinen sofort auf der Karte
  - Nutzung der korrekten Objektklasse `XP_PTO` statt `XP_TPO` für punktförmige Textannotationen (a916c05d)
  - XPlanGML-Import/Export von Präsentationsobjekten

- Kartenanzeige von Objekten der Klasse `SO_Denkmalschutzrecht` verbessert (e12f75a8)
- Weitere Tooltips beim Bearbeiten von Attributen (cce65474)
- Vererbungshierarchie für externe Referenzen angepasst, um das XPlanung-Schema besser abzubilden (a9debc85)
  
#### Fehlerbehebungen

- Attribute mit dem Datentyp `Angle` erlauben gebrochene Zahlen wie in GML-Spezifikation vorgegeben (e289a41c) 
- Falsche Default-Werte bei den Zeilen/Spalten von Nutzungsschablonen behoben (f6c7dfeb)
- Tooltips mit langem Textinhalt überdecken nicht mehr die gesamte Bildschirmbreite (24c2b4dd)
- fehlende Hervorhebung von Pflichtattributen beim Erstellen von Plänen hinzugefügt (24c2b4dd)

### [1.8.0] - 06.01.2023

#### Neue Funktionen

- Überprüfung der Konformitätsbedingungen für Flächennutzungspläne
- neue Objektklassen für nachrichtliche Übernahmen im FNP:
  - `SO_Denkmalschutzrecht`, `SO_Schienenverkehrsrecht`, `SO_SchutzgebietWasserrecht`

#### Veränderungen

- Überarbeitung der Funktionen zum Annotatieren von Planwerken:
  - neues Widget zum Ändern des SVG-Symbols einer Annotation (#35)
  - verbesserte Sortierung der Symbolbibliothek (7824d697, 1a672240)
  - neue Funktion zum Verschieben von Annotationen auf der Karte (#34)
  - neue Funktion zum Abfragen von Annotationen auf der Karte

- Überarbeitung der Geometrievalidierung (#42): 
  - vollständig asynchrone Ausführung der Validierung (QGIS bleibt für andere Funktionen bedienbar)
  - Starke Verbesserung der Geschwindigkeit der Validierung durch
    - Nutzung von R-Tree Spatial Index zur Vermeidung von leistungsintensiven Geometrievergleichen
    - Weniger und besser optimierte SQL-Abfragen
    - -> 80% schneller auf kleinen Planwerken (ca. 100 Objekte), bis zu 93% schneller auf großen Planwerken (ca. 1000 Objekte)

- Tooltips zur Erklärung aller XPlanung-Attribute in sämtlichen Formularen (34b536f4)
- neues Framework für Enum-Werte, die erlauben, keine Auswahl zu treffen (b992a597)
  
#### Fehlerbehebungen

- Falsche Kardinalität des Attributs `sondernutzung` behoben (94d8da63)

### [1.7.0] - 28.10.2022

#### Neue Funktionen

- Neue Objektklassen für Flächennutzungspläne
- Abfrage-Tool ermöglicht das Identifizieren von Präsentationsobjekten auf dem Kartencanvas

#### Veränderungen

- Performance:
  - Dateiinhalte werden nur bei Bedarf aus der Datenbank geladen (2ea67614)
  - Datenbankabfragen laden nur noch benötigte Spalten (c0c79ada)
  - Dateireferenzen größer als 100MB werden nicht mehr erlaubt (63562b5a)

- Usability:
  - bessere Beschreibungen der Attribute (17dc8efb)
  - Objektbearbeitung im Objektbaum kann mit Doppelclick aufgerufen werden (c4da5383)
  - Datenobjekte werden asynchron gespeichert, UI bleibt bedienbar (b947081d)
  - Anzeige von unnötigen Attributen entfernt (042f58e5)
  - Aussehen des Fensters beim Zeigen von Planwerken mit langem Namen verbessert (f2a3ae13, 37352e14)

- Kartensymbole vergrößert (3ea4ef57)
- Unterstützung für QGIS-Versionen unter 3.22 aufgehoben (63f5b598)
- größere Auswahl an SVG-Symbolen zum Annotieren der Planwerke (e83f7827)

#### Fehlerbehebungen

- Fehler beim Anzeigen von Fenstern mit horizantalem Scroll behoben (a272236a)
- Änderungen von Plannamen werden überall korrekt angezeigt (a768c63a)
- Rasterlayer werden beim Neuladen des Projekts auch neu gerendert (1c028492)
- Export von Enum-Listen ins XPlanGML korrigiert (91b28c2e)
- fehlende Layer-Felder zur korrekten regelbasierten Anzeige bestimmter Layer hinzugefügt (c52c3809)
- Tippfehler im Attributnamen `sondernutzung` behoben (191c57b3)
- Tippfehler in Werten des Enums `FP_ZweckbestimmungStrassenverkehr` behoben (5bd30cbb)
- Fehlende Attribute von Hinzugefügten Datenobjekten werden sofort neugeladen (482baeb4)
- Fehler beim Import von XPlanGML-Dokumenten mit Top-Level-Namespace behoben (3068a8e2)
- fehlende Dokumente beim Export ins ZIP-Archiv (389f9d9c)
- Ladeanimation stoppt bei Fehlern im Prozess des Hinzufügens von Datenobjekten (58421ebe)
- XPlanung MeasureTypes (Winkel, Volumen, etc.) mit korrektem Datentyp in der Datenbank gespeichert (8542387d)


- Komplieren von UI-Files mit custom top level widgets ermöglicht (8594099d)
- Fehler beim Generieren von Datenbank Revisionen mit Geometrie-Spalten behoben (2709a36f)

### [1.6.0] - 29.08.2022

#### Neue Funktionen

- Darstellung von Baunutzungsschablonen (`XP_Nutzungsschablone`):
    - Möglichkeit zum Aktivieren/Deaktivieren der Nutzungschablone für Baugebietsflächen
    - Bearbeiten von Form, Größe und Anordnung der tabellarischen Darstellung
    - Identifikation und beliebige Positionierung auf der Karte über das Abfrage-Werkzeug
    - XPlanGML-Export angelegter Baunutzungsschablonen
- Neue Option zum Bearbeiten/Zuweisen der Gemeinde eines Planwerks aus dem Detail-Fenster
- Neues QGIS-Verarbeitungswerkzeug zum Export aller Bauleitpläne (Batch-Export)

#### Veränderungen

- Abfrage-Werkzeug lässt sich mit Hotkey öffnen (d46c2912)
- Auswahl des Planwerks bleibt über verschiedene Fenster synchronisiert (85fda4cd)
- Geltungsbereich-Validierung beim Zuweisen von Geometrien zu einzelnen Planinhalten (c1471e17)
- Interne Verarbeitung von `XP_Gemeinde`-Objekten überarbeitet, Nutzung des Attributs `ortsteilName` wird dadurch 
  ermöglicht (06c086f9, 73e8a043)
- Interface für die Übernahme von XPlanung-Daten aus Civil (79b57bed)
- Überprüfung des korrekten Datenbank-Schemas bei Verbindungsaufbau (15767bef)

#### Fehlerbehebungen

- Fehler beim Export von Planwerken mit Sonderzeichen behoben (a3ea1f22)
- XPlanung-Kennzeichen wird auch beim Verschieben der Layer in Gruppen erhalten (0ffb3e86)
- Fehler behoben, durch den Knoten nicht sofort im Objektbaum erschienen (08a2b6fc)
- Fehler beim Import von XPlanGML, die das `wirdDargestelltDurch`-Attribut enthalten, behoben (b642c86c)
- Unglückliche Bezeichnung der Bereichs-Layer bei Nutzung mehrerer Bereiche behoben (80279eda)
- Auswahl des Features beim Zuweisen von Geometrien (`QgsFeaturePickerWidget`) führt nicht mehr dazu, 
  dass Eingabeelemente größer als das Fenster anwachsen (14218bb5)
- leere Attributgruppen erscheinen nicht mehr im Dialog zum Erstellen von Planinhalten (1129b97e)
- Auswahlliste der Planwerke wechselt nicht mehr zum ersten Objekt beim Verlieren des Fokus (0ddf379a)
- Dialog zum Bearbeiten der Stammdaten kann nicht mehr ohne Datenbanl-Verbindung geööfnet werden (f2aa326)
- Fehlender Titel des Fenster zum Bearbeiten von XPlanung-Objekten hinzugefügt (1acce23)


- Falsches Wurzelverzeichnis beim Generieren eines Release (de1cb31)
- xsd-Files werden zur Schema-Validierung nicht mehr online-abgerufen, damit können Tests auch ohne Internet
  durchgeführt werden (1baf763b)


### [1.5.2] - 29.06.2022

#### Neue Funktionen

- Bearbeiten von Datenobjekten wie `XP_Gemeinde` und `XP_Plangeber`:
  - neuer Dialog zum Erstellen, Bearbeiten und Löschen von Datenobjekten 
  - Kontextmenu zum Bearbeiten und Löschen beim Erstellen eines Planwerks
- Neue 'SAGis'-Toolbar, die alle SAGis-Werkzeuge gruppiert

#### Veränderungen

- Installationsprogramm führt Prozesse im Hintergrund aus (b8ab4f0f)
- Fehlende Konformitätsbedingung 3.2.5.1 hinzugefügt (42729e62)

#### Fehlerbehebungen

- Fehler behoben, durch den das Abfragewerkzeug nicht das Attributfenster öffnen konnte (8ed3c71e)

### [1.5.1] - 17.06.2022

#### Neue Funktionen

- Objektbaum unterstützt Sortieren (nach Objekthierarchie, Alphabet und Kategorie) und Filtern 

#### Veränderungen

- mehr Tooltips (d5c0f2a5)
- bessere Eingabefelder für `Boolean` Werte (a2b2d593)
- bessere Eingabefelder für Datumslisten (c3e71c18)
- bessere Eingabefelder für Datumswerte, die auch leere Eingaben erlauben (59767fba)
- verbessertes Aussehen der Formulare durch gleiche Ausrichtung und Breite aller Eingabeelemente (2df91316)
- neu hinzugefügte Objekte werden im Objektbaum markiert (7f578267)
- weniger auffälliger Farb-Effekt beim Auswählen von Objekten im Objektbaum + Hervorheben der Objekte beim Hovern (6da89a98)

#### Fehlerbehebungen

- kleine Fehlerbehebungen der in 1.5.0 überarbeiteten Eingabeformulare:
  - Fehler beim Einlesen von Datumswerten und `MeasureTypes` behoben (fb17429b)
  - Validierung wird nun auch beim Bearbeiten von Attributen korrekt angewendet (324f4fb3)
  - neuer visueller Stil wird auch auf alte Elemente korrekt angewendet (db6a9bca)
- Default-Werte erscheinen beim Bearbeiten einzelner Attribute (10737af8)
- Fehler behoben, bei dem leere Eingabeformulare angezeigt wurden (415f6f55)
- Fehler durch nicht geschlossenen Dateizugriff behoben (5da6cba0)
- Funktionalität des _Verwerfen_-Buttons beim Bearbeiten von Attributen wiederhergestellt (f5409d45)
- Fehler bei der `RegEx`-Validierung behoben (24cabdec)
- Fehler behoben, durch den Beschriftungen breiter als das Fenster erschienen (24cabdec)
- Fehler behoben, durch den das Abfragewerkzeug nicht das Attributfenster öffnen konnte (08b94152)
- Löschen von mehreren aufeinanderfolgenden Objekten im Objektbaum korrigiert (460491db)

### [1.5.0] - 11.05.2022

#### Neue Funktionen

- `Darstellungsoptionen`: Neues Fenster zum Anpassen von Größe und Drehwinkel von Präsentationsobjekten
- Neue Objektarten:
  - `BP_SchutzPflegeEntwicklungsFlaeche`, `BP_Wegerecht`, `RP_Plan`, `LP_Plan`

#### Veränderungen

- Verbesserung der Nutzungsfreundlichkeit aller Eingabeformulare:
  - Beschreibung und Link zum Navigieren zu abhängigen Objekten
  - Fehlerhafte Eingaben in Formularen werden alle gleichermaßen visuell hervorgehoben
  - Eingabeformulare fokussieren automatisch fehlerhafte Eingaben
- Planinhalte mit fehlenden oder fehlerhaften Geometrien werden nicht mehr importiert (33fe00f8)

#### Fehlerbehebungen

- Planwerk-Details schließt nun wenn kein Planwerk mehr vorhanden ist (358b5883)
- Präsentationsobjekte werden nach Erfassung dem Objektbaum hinzugefügt (6944054b)
- Einige Beziehung zwischen Objektklassen von XPlanung korrigiert (Multiplizitäten, korrekte Vererbungshierarchie, etc.)
- fehlerhafter Zustand der Schaltfläche zum Speichern der Einstellungen behoben (a0ef802c)
- Schaltflächen werden korrekt deaktiviert, wenn kein Plan vorhanden ist (07833818)
- fehlerhafte Platzierung von Symbolen außerhalb der zugehörigen Planflächen behoben (c0e05de5)
- Fehler behoben, durch den auf manchen Rechnern keine Log-Datei geschrieben wurde (77cff8b4)
- Das Hervorheben von Präsentationsobjekten auf der Karte funktioniert nun richtig (0153daaf)

#### Verschiedenes

- Ab Version 1.5.0 existiert nun ein Installationsprogramm, welches das QGIS Plugin und alle Python-Abhängigkeiten installiert.

### [1.4.3] - 11.03.2022

#### Neue Funktionen

- Import von ZIP-Archiven mit Plandokumenten und externen Referenzen 
- Import von Punktgeometrien in Plandokumenten
- [build] SAGis XPlanung kann mit dem Cython-Compiler in C-Programmcode übersetzt werden

#### Veränderungen

- Das Wechseln zwischen Planwerken blockiert nicht mehr die Benutzeroberfläche (150f3e6)
- Performance-Verbesserungen bei der Geometrievalidierung (5a8f4d1)
- Dockwidget-Fenster lassen sich nur Rechts und Links andocken (cce598a)
- Nutzung des `pyqtSlot`-Dekorator für alle Slot-Funktion bringt leichte Performanceverbesserung (95aaa76)
- Animation beim Ladevorgang des Detail-Fensters (44a2175)
- Neues Icon für das Plugin (9d3f876)
- Geometrien lassen sich nicht mehr im Attribut-Fenster bearbeiten (5c50718)

#### Fehlerbehebungen

- Button zum Speichern erscheint nicht mehr ungwünscht beim Verschieben des Detail-Fensters (36bc8ad)
- Das Detail-Fenster wächst nicht mehr größer als die gesamte QGIS-Anwendung (4c34a81)
- fehlendes Vorschaubild für Klasse `BP_AnpflanzungBindungErhaltung` hinzugefügt (87ebf86)
- Objektbaum wird nach dem Hinzufügen neuer Objekte korrekt aktualisiert (d9288ac)
- fehlerhafte Validierung der Gemeinde-Auswahl korrigiert (4b974a9)
- Fehler behoben, durch den es möglich war, die Fenstergröße kleiner als den Inhalt anzupassen (d4aa56a)

### [1.4.2] - 07.02.2022

#### Neue Funktionen

- berechnungsintensive Funktionen blockieren nicht mehr die Benutzeroberfläche
- Exportfunktion unterstützt auch Punktgeometrien
- neue Einstellungs-Option zum Anpassen des Exportpfades für externe Referenzen

#### Veränderungen

- XPlanung - Map Tool lässt sich besser deaktivieren (c55fa60c)
- Nutzung der QGIS - Einstellungen zum Speichern von Datenbankinformationen etc.
- Dialog für Einstellungen überarbeitet (bessere Beschriftungen von Labels und Buttons, besserer Gruppierung der Menüpunkte)
- Exportfunktion überprüft Dateiname auf unerlaubte Zeichen und entfernt diese (e481e512)

#### Fehlerbehebungen

- bei sich überlagernden Geometrien wird die korrekte Auswahl identifiziert (dd2e09bd)
- Attribut `flaechenschluss` ist nicht mehr sichtbar beim Erfassen von Punktgeometrien (c1c78c8e)
- Planwerke werden beim Wechseln der Datenbank aktualisiert (4ef0551)
- PostGIS Verbindungen werden in bestimmten Fällen besser erkannt  (da091820)

### [1.4.1] - 21.01.2022

#### Neue Funktionen

- Kartenwerkzeug zum Konfigurieren und Abfragen von Planinhalten

#### Veränderungen

- keine Temporärlayer-Warnung für XPlanung-Layer (46ceba9)
- Auswahl von Objekten aus sich überschneidenden Layer möglich (897c36d)

#### Fehlerbehebungen

- Fehler beim Erstellen von Planwerken wenn kein Layer vorhanden war behoben (2379b5e)
- fehlerhafte Vorschauwerte bei der Bearbeitung von Auswahllisten entfernt (4ef0551)
- Fehler beim Import von FNP's behoben (2336652)

### [1.4.0] - 21.01.2022

#### Neue Funktionen

- neue Objektarten:
    - `BP_BauLinie`, `BP_BesondererNutzungszweckFlaeche`, `BP_GemeinbedarfsFlaeche`, 
      `BP_SpielSportanlagenFlaeche`, `BP_GruenFlaeche`, `BP_LandwirtschaftsFlaeche`,
      `BP_WaldFlaeche`, `BP_StrassenVerkehrsFlaeche`, `BP_GewaesserFlaeche`, 
      `BP_StrassenbegrenzungsLinie`, `BP_VerkehrsflaecheBesondererZweckbestimmung`, 
      `BP_VerEntsorgung`, `BP_AnpflanzungBindungErhaltung`

#### Veränderungen

- Import von XPlanGML-Dokumenten für Multipart-Geometrien `MultiSurface` und `MultiCurve` (728dc80)
- Darstellung aller Objektarten überarbeitet: Symbolisierung passt sich der Zweckbestimmung von Objekten an

#### Fehlerbehebungen

- Attribut `flaechenschluss` ist nicht mehr sichtbar beim Erfassen von Liniengeometrien (971aa5e)
- Fehler behoben, der bewirkte, dass das Detail-Fenster nicht erschien (a566df4)
- Fehler beim Abbruch der Bestätigung zum Löschen von Objekten behoben (0063126)

### [1.3.1] - 07.01.2022

#### Neue Funktionen

- Geometrievalidierung:
    - Prüfung doppelter Stützpunkte
    - Prüfung des Flächenschluss (Überschneidungen von Planinhalten, Geometrien außerhalb des Geltungsbereich und fehlende Flächen)
    - alle Geometriefehler können auf der Karte markiert werden
- Funktion zum Erzwingen des Flächenschluss (füllt Flächen ohne geplante Nutzung)
- Anpassungen von Geometrien der Planinhalte über QGIS-Funktionen wird in die Datenbank übernommen
- Funktion zum Erfassen von Datenobjekten (bspw. `XP_ExterneReferenz`) aus dem Objektbaum

#### Veränderungen

- Dialoge für einzelne Pläne sind jetzt ein `DockWidget` wie das Hauptfenster (5c56991)
- Größere Eingabefelder für mehrzeilige Kommentare (f840f88)
- Geometrie wird als besser lesbares WKT anstatt WKB angezeigt (6f859d3)

#### Fehlerbehebungen

- `rechtscharakter` ist jetzt eine notwendige Angabe (5c25f5d)
- Anzeige von Auswahlwerten korrigiert (df4555f)
- Indikatoren im Layerbaum werden beim verschieben der Knoten erhalten (18d9c3d)

### [1.3.0] - 29.11.2021

#### Neue Funktionen

- Schaltfläche zum Aktualisieren eines geladenen Planwerks im LayerTree

#### Veränderungen

- bessere Validierung bei der Zuordnung von Planinhalten zu Planwerken ohne Bereich
- Auswahl von Geometrien erlaubt neben 'normalen' Geometrien, jetzt auch `CurvePolygon`, `CompoundCurve` und `MultiCurve` 

#### Fehlerbehebungen

- Falsche Anzeige von Layer-Symbolisierungen, bei Layern mit unterschiedlichen XPlanung-Typen
- kritischer Fehler behoben, der Abstürze beim (zweiten) Speichern von Projekten verursachte
- Fehler behoben, bei dem nur abwechselnd Symbole oder Text-Annotationen angezeigt wurden

### [1.2.0] - 22.11.2021 

> Version enthält einen kritischen Fehler, der QGIS beim Speichern von Projekten zum Absturz bringt!
> Alle geänderten Projektinhalte gehen dabei verloren!

#### Neue Funktionen

- vollvektorielle Erfassung von Planinhalten
- Bearbeiten und Löschen von erfassten Planinhalten
- Planwerk mit Präsentationsobjekten (Text oder Symbole) annotieren

#### Veränderungen

- weitere Validierung der Konformitätsbedingungen
- einige Verbesserungen der Benutzeroberfläche durch passendere Widgets, mehr Tooltips und Hinweise
- bessere Validierung von fehlerhaften Eingaben

#### Fehlerbehebungen

- Fehler beim Exportieren von Enum-Werten
- Anzeigefehler beim Laden von Liniengeometrien
- fehlerhafte Deaktivierung von Schaltflächen
- Doppeltes Laden von Rasterbildern
- Absturz beim Rendern von FNP's

### [1.1.0] - 24.08.2021

#### Neue Funktionen

- teilvektorielle Erfassung von Planinhalten für BPläne und FNP
- Verknüpfung von externen Referenzen mit Planwerken
- Anzeige erfasster Planwerke auf der QGIS-Karte
