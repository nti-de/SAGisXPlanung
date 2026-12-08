# Unterstützte Objektarten
<div><span class="full-label">Vollversion</span></div>

Diese Übersicht listet alle Objektarten (Fachobjekte) aus dem XPlanung-Datenmodell, die in SAGis XPlanung als
[Planinhalte mit Raumbezug](../add-plancontent.md) erfasst, bearbeitet und auf der Karte dargestellt werden können.

Die Spalte **Verfügbar seit** gibt an, ab welcher Version von SAGis XPlanung eine Objektart für die jeweilige
XPlanung-Version zur Verfügung steht. XPlanung 6.0 wird seit SAGis XPlanung 2.0.0 unterstützt.

!!! info

    Präsentationsobjekte und Datenobjekte ohne Geometrie sind in dieser Übersicht nicht aufgeführt.

<div class="object-types" markdown>

<div class="object-types__search">
  <input type="search" class="md-input object-types__input" placeholder="Objektart suchen, z. B. Baugrenze, BP_Gruen, Lärm, 2.14 …" aria-label="Objektarten durchsuchen" autocomplete="off">
</div>

=== "XPlanung 6.0"

    **Bebauungsplan**
    { .object-types__group }

    | Objektart | Fachschema-Paket | Geometrie | Verfügbar seit |
    |-----------|------------------|-----------|:--------------:|
    | `BP_AbgrabungsFlaeche`<br><small>Flächen für Aufschüttungen, Abgrabungen oder für die Gewinnung von Bodenschätzen (§9, Abs. 1, Nr. 17 BauGB)).</small> | Aufschüttung, Abgrabung, Bodenschätze | Fläche | 2.3.0 |
    | `BP_AufschuettungsFlaeche`<br><small>Flächen für Aufschüttungen, Abgrabungen oder für die Gewinnung von Bodenschätzen (§ 9 Abs. 1 Nr. 17 und Abs. 6 BauGB).</small> | Aufschüttung, Abgrabung, Bodenschätze | Fläche | 2.3.0 |
    | `BP_AbstandsFlaeche`<br><small>Festsetzung eines vom Bauordnungsrecht abweichenden Maßes der Tiefe der Abstandsfläche gemäß § 9 Abs 1. Nr. 2a BauGB</small> | Bebauung | Fläche | 2.14.0 |
    | `BP_AbweichungVonBaugrenze`<br><small>Linienhafte Festlegung des Umfangs der Abweichung von der Baugrenze (§23 Abs. 3 Satz 3 BauNVO).</small> | Bebauung | Linie | 2.14.0 |
    | `BP_AbweichungVonUeberbaubarerGrundstuecksFlaeche`<br><small>Flächenhafte Festlegung des Umfangs der Abweichung von der überbaubaren Grundstücksfläche (§23 Abs. 3 Satz 3 BauNVO).</small> | Bebauung | Fläche | 2.14.0 |
    | `BP_BaugebietsTeilFlaeche`<br><small>Teil eines Baugebiets mit einheitlicher Art der baulichen Nutzung.</small> | Bebauung | Fläche | 2.0.0 |
    | `BP_BauGrenze`<br><small>Festsetzung einer Baugrenze (§9 Abs. 1 Nr. 2 BauGB, §22 und 23 BauNVO).</small> | Bebauung | Linie | 2.0.0 |
    | `BP_BauLinie`<br><small>Festsetzung einer Baulinie (§9 Abs. 1 Nr. 2 BauGB, §22 und 23 BauNVO).</small> | Bebauung | Linie | 2.0.0 |
    | `BP_BesondererNutzungszweckFlaeche`<br><small>Festsetzung einer Fläche mit besonderem Nutzungszweck, der durch besondere städtebauliche Gründe erfordert wird (§9 Abs. 1 Nr. 9 BauGB.).</small> | Bebauung | Fläche | 2.0.0 |
    | `BP_GebaeudeFlaeche`<br><small>Grundrissfläche eines existierenden Gebäudes</small> | Bebauung | Fläche | 2.14.0 |
    | `BP_GebaeudeStellung`<br><small>Gestaltungs-Festsetzung der Firstrichtung, oder Dach-Ausrichtung, beruhend auf Landesrecht, gemäß §9 Abs. 4 BauGB.</small> | Bebauung | Linie | 2.14.0 |
    | `BP_GemeinschaftsanlagenFlaeche`<br><small>Fläche für Gemeinschaftsanlagen für bestimmte räumliche Bereiche wie Kinderspielplätze, Freizeiteinrichtungen, Stellplätze und Garagen (§ 9 Abs. 1 Nr. 22 BauGB)</small> | Bebauung | Fläche | 2.14.0 |
    | `BP_NebenanlagenAusschlussFlaeche`<br><small>Festsetzung einer Fläche für die Einschränkung oder den Ausschluss von Nebenanlagen nach §14 Absatz 1 Satz 3 BauNVO.</small> | Bebauung | Fläche | 2.10.0 |
    | `BP_NebenanlagenFlaeche`<br><small>Fläche für Nebenanlagen, die auf Grund anderer Vorschriften für die Nutzung von Grundstücken erforderlich sind, wie Spiel-, Freizeit- und Erholungsflächen sowie die Fläche für …</small> | Bebauung | Fläche | 2.3.0 |
    | `BP_NichtUeberbaubareGrundstuecksflaeche`<br><small>Festlegung der nicht-überbaubaren Grundstücksfläche</small> | Bebauung | Fläche | 2.14.0 |
    | `BP_PersGruppenBestimmteFlaeche`<br><small>Fläche, auf denen ganz oder teilweise nur Wohngebäude errichtet werden dürfen, die für Personengruppen mit besonderem Wohnbedarf bestimmt sind (§9, Abs. 1, Nr. 8 BauGB)</small> | Bebauung | Fläche | 2.14.0 |
    | `BP_RegelungVergnuegungsstaetten`<br><small>Festsetzung nach §9 Abs. 2b BauGB (Zulässigkeit von Vergnügungsstätten).</small> | Bebauung | Fläche | 2.14.0 |
    | `BP_SpezielleBauweise`<br><small>Festsetzung der speziellen Bauweise / baulichen Besonderheit eines Gebäudes oder Bauwerks.</small> | Bebauung | Fläche | 2.14.0 |
    | `BP_UeberbaubareGrundstuecksFlaeche`<br><small>Festsetzung der überbaubaren Grundstücksfläche (§9, Abs. 1, Nr. 2 BauGB).</small> | Bebauung | Fläche | 2.5.0 |
    | `BP_WohngebaeudeFlaeche`<br><small>Fläche für die Errichtung von Wohngebäuden in einem Bebauungsplan zur Wohnraumversorgung gemäß §9 Absatz 2d BauGB. Das Maß der baulichen Nutzung sowie Festsetzungen zur Bauweise …</small> | Bebauung | Fläche | 2.10.0 |
    | `BP_GemeinbedarfsFlaeche`<br><small>Einrichtungen und Anlagen zur Versorgung mit Gütern und Dienstleistungen des öffentlichen und privaten Bereichs, hier Flächen für den Gemeindebedarf (§9, Abs. 1, Nr.5 und Abs. 6 …</small> | Gemeinbedarf, Spiel- und Sportanlagen | Fläche | 2.0.0 |
    | `BP_SpielSportanlagenFlaeche`<br><small>Einrichtungen und Anlagen zur Versorgung mit Gütern und Dienstleistungen des öffentlichen und privaten Bereichs, hier Flächen für Sport- und Spielanlagen (§9, Abs. 1, Nr. 5 und …</small> | Gemeinbedarf, Spiel- und Sportanlagen | Fläche | 2.0.0 |
    | `BP_GruenFlaeche`<br><small>Festsetzungen von öffentlichen und privaten Grünflächen (§ 9, Abs. 1, Nr. 15 BauGB).</small> | Landwirtschaft, Wald- und Grünflächen | Fläche | 2.0.0 |
    | `BP_KleintierhaltungFlaeche`<br><small>Fläche für die Errichtung von Anlagen für die Kleintierhaltung wie Ausstellungs- und Zuchtanlagen, Zwinger, Koppeln und dergleichen (§ 9 Abs. 1 Nr. 19 BauGB).</small> | Landwirtschaft, Wald- und Grünflächen | Fläche | 2.14.0 |
    | `BP_LandwirtschaftsFlaeche`<br><small>Festsetzungen für die Landwirtschaft (§ 9, Abs. 1, Nr. 18a BauGB)</small> | Landwirtschaft, Wald- und Grünflächen | Fläche | 2.0.0 |
    | `BP_WaldFlaeche`<br><small>Festsetzung von Waldflächen (§ 9, Abs. 1, Nr. 18b BauGB).</small> | Landwirtschaft, Wald- und Grünflächen | Fläche | 2.0.0 |
    | `BP_RichtungssektorGrenze`<br><small>Linienhafte Repräsentation einer Richtungssektor-Grenze</small> | Lärm | Linie | 2.14.0 |
    | `BP_ZusatzkontingentLaerm`<br><small>Parametrische Spezifikation von zusätzlichen Lärmemissionskontingenten für einzelne Richtungssektoren (DIN 45691, Anhang 2).</small> | Lärm | Punkt | 2.14.0 |
    | `BP_ZusatzkontingentLaermFlaeche`<br><small>Flächenhafte Spezifikation von zusätzlichen Lärmemissionskontingenten für einzelne Richtungssektoren (DIN 45691, Anhang 2).</small> | Lärm | Fläche | 2.14.0 |
    | `BP_AnpflanzungBindungErhaltung`<br><small>Festsetzung des Anpflanzens von Bäumen, Sträuchern und sonstigen Bepflanzungen; Festsetzung von Bindungen für Bepflanzungen und für die Erhaltung von Bäumen, Sträuchern und …</small> | Naturschutz, Landschaftsbild, Naturhaushalt | Punkt, Linie, Fläche | 2.0.0 |
    | `BP_AusgleichsFlaeche`<br><small>Festsetzung einer Fläche zum Ausgleich im Sinne des § 1a Abs.3 und §9 Abs. 1a BauGB.</small> | Naturschutz, Landschaftsbild, Naturhaushalt | Fläche | 2.14.0 |
    | `BP_AusgleichsMassnahme`<br><small>Festsetzung einer Einzelmaßnahme zum Ausgleich im Sinne des § 1a Abs.3 und §9 Abs. 1a BauGB.</small> | Naturschutz, Landschaftsbild, Naturhaushalt | Punkt, Linie, Fläche | 2.14.0 |
    | `BP_EingriffsBereich`<br><small>Bestimmt einen Bereich, in dem ein Eingriff nach dem Naturschutzrecht zugelassen wird, der durch geeignete Flächen oder Maßnahmen ausgeglichen werden muss.</small> | Naturschutz, Landschaftsbild, Naturhaushalt | Fläche | 2.14.0 |
    | `BP_SchutzPflegeEntwicklungsFlaeche`<br><small>Umgrenzung von Flächen für Maßnahmen zum Schutz, zur Pflege und zur Entwicklung von Natur und Landschaft (§9 Abs. 1 Nr. 20 und Abs. 4 BauGB)</small> | Naturschutz, Landschaftsbild, Naturhaushalt | Fläche | 2.0.0 |
    | `BP_SchutzPflegeEntwicklungsMassnahme`<br><small>Maßnahmen zum Schutz, zur Pflege und zur Entwicklung von Natur und Landschaft (§9 Abs. 1 Nr. 20 und Abs. 4 BauGB).</small> | Naturschutz, Landschaftsbild, Naturhaushalt | Punkt, Linie, Fläche | 2.15.0 |
    | `BP_AbstandsMass`<br><small>Darstellung von Maßpfeilen oder Maßkreisen in BPlänen, um eine eindeutige Vermassung einzelner Festsetzungen zu erreichen.</small> | Sonstiges | Linie | 2.14.0 |
    | `BP_FestsetzungNachLandesrecht`<br><small>Festsetzung nach § 9 Nr. (4) BauGB.</small> | Sonstiges | Punkt, Linie, Fläche | 2.14.0 |
    | `BP_FreiFlaeche`<br><small>Umgrenzung der Flächen, die von der Bebauung freizuhalten sind, und ihre Nutzung (§ 9 Abs. 1 Nr. 10 BauGB).</small> | Sonstiges | Fläche | 2.14.0 |
    | `BP_GenerischesObjekt`<br><small>Klasse zur Modellierung aller Inhalte des Bebauungsplans,die durch keine andere spezifische XPlanung Klasse repräsentiert werden können.</small> | Sonstiges | Punkt, Linie, Fläche | 2.3.0 |
    | `BP_HoehenMass`<br><small>Festsetzungen nach §9 Abs. 1 Nr. 1 BauGB für übereinanderliegende Geschosse und Ebenen und sonstige Teile baulicher Anlagen (§9 Abs.3 BauGB), sowie Hinweise auf Geländehöhen.</small> | Sonstiges | Punkt, Linie, Fläche | 2.14.0 |
    | `BP_KennzeichnungsFlaeche`<br><small>Flächen für Kennzeichnungen gemäß §9 Abs. 5 BauGB.</small> | Sonstiges | Fläche | 2.4.0 |
    | `BP_NutzungsartenGrenze`<br><small>Abgrenzung unterschiedlicher Nutzung, z.B. von Baugebieten wenn diese nach PlanzVO in der gleichen Farbe dargestellt werden, oder Abgrenzung unterschiedlicher Nutzungsmaße …</small> | Sonstiges | Linie | 2.2.0 |
    | `BP_UnverbindlicheVormerkung`<br><small>Unverbindliche Vormerkung späterer Planungsabsichten.</small> | Sonstiges | Punkt, Linie, Fläche | 2.14.0 |
    | `BP_Veraenderungssperre`<br><small>Ausweisung einer Veränderungssperre, die nicht den gesamten Geltungsbereich des Plans umfasst.</small> | Sonstiges | Fläche | 2.14.0 |
    | `BP_Wegerecht`<br><small>Festsetzung von Flächen, die mit Geh-, Fahr-, und Leitungsrechten zugunsten der Allgemeinheit, eines Erschließungsträgers, oder eines beschränkten Personenkreises belastet sind (§ …</small> | Sonstiges | Punkt, Linie, Fläche | 2.0.0 |
    | `BP_Immissionsschutz`<br><small>Festsetzung einer von der Bebauung freizuhaltenden Schutzfläche und ihre Nutzung, sowie einer Fläche für besondere Anlagen und Vorkehrungen zum Schutz vor schädlichen …</small> | Umwelt | Punkt, Linie, Fläche | 2.3.0 |
    | `BP_TechnischeMassnahmenFlaeche`<br><small>Fläche für technische oder bauliche Maßnahmen nach § 9, Abs. 1, Nr. 23 BauGB.</small> | Umwelt | Fläche | 2.14.0 |
    | `BP_VerEntsorgung`<br><small>Flächen und Leitungen für Versorgungsanlagen, für die Abfallentsorgung und Abwasserbeseitigung sowie für Ablagerungen (§9 Abs. 1, Nr. 12, 14 und Abs. 6 BauGB).</small> | Ver- und Entsorgung | Punkt, Linie, Fläche | 2.0.0 |
    | `BP_ZentralerVersorgungsbereich`<br><small>Zentraler Versorgungsbereich gem. § 9 Abs. 2a BauGB</small> | Ver- und Entsorgung | Fläche | 2.14.0 |
    | `BP_BereichOhneEinAusfahrtLinie`<br><small>Bereich ohne Ein- und Ausfahrt (§ 9 Abs. 1 Nr. 11 und Abs. 6 BauGB).</small> | Verkehr | Linie | 2.2.0 |
    | `BP_EinfahrtPunkt`<br><small>Punktförmig abgebildete Einfahrt (§9 Abs. 1 Nr. 11 und Abs. 6 BauGB).</small> | Verkehr | Punkt | 2.2.0 |
    | `BP_EinfahrtsbereichLinie`<br><small>Linienhaft modellierter Einfahrtsbereich (§9 Abs. 1 Nr. 11 und Abs. 6 BauGB).</small> | Verkehr | Linie | 2.14.0 |
    | `BP_StrassenbegrenzungsLinie`<br><small>Straßenbegrenzungslinie (§ 9 Abs. 1 Nr. 11 und Abs. 6 BauGB) . Durch die Digitalisierungsreihenfolge der Linienstützpunkte muss sichergestellt sein, dass die abzugrenzende …</small> | Verkehr | Linie | 2.0.0 |

    **Flächennutzungsplan**
    { .object-types__group }

    | Objektart | Fachschema-Paket | Geometrie | Verfügbar seit |
    |-----------|------------------|-----------|:--------------:|
    | `FP_Abgrabung`<br><small>Flächen für Aufschüttungen, Abgrabungen oder für die Gewinnung von Bodenschätzen (§5, Abs. 2, Nr. 8 BauGB).</small> | Aufschüttung, Abgrabung, Bodenschätze | Punkt, Linie, Fläche | 2.6.0 |
    | `FP_Aufschuettung`<br><small>Flächen für Aufschüttungen, Abgrabungen oder für die Gewinnung von Bodenschätzen (§5, Abs. 2, Nr. 8 BauGB).</small> | Aufschüttung, Abgrabung, Bodenschätze | Punkt, Linie, Fläche | 2.6.0 |
    | `FP_BebauungsFlaeche`<br><small>Darstellung einer für die Bebauung vorgesehenen Fläche (§ 5, Abs. 2, Nr. 1 BauGB).</small> | Bebauung | Fläche | 2.0.0 |
    | `FP_KeineZentrAbwasserBeseitigungFlaeche`<br><small>Baufläche, für die eine zentrale Abwasserbeseitigung nicht vorgesehen ist (§ 5, Abs. 2, Nr. 1 BauGB).</small> | Bebauung | Fläche | 2.14.0 |
    | `FP_Gemeinbedarf`<br><small>Darstellung von Flächen für den Gemeinbedarf nach § 5, Abs. 2, Nr. 2 BauGB.</small> | Gemeinbedarf | Punkt, Linie, Fläche | 2.0.0 |
    | `FP_SpielSportanlage`<br><small>Darstellung von Flächen für Spiel- und Sportanlagen nach §5, Abs. 2, Nr. 2 BauGB.</small> | Gemeinbedarf | Punkt, Linie, Fläche | 2.0.0 |
    | `FP_Gruen`<br><small>Darstellung einer Grünfläche nach § 5, Abs. 2, Nr. 5 BauGB,</small> | Landwirtschaft, Wald und Grün | Punkt, Linie, Fläche | 2.0.0 |
    | `FP_Landwirtschaft`<br><small>Darstellung einer Landwirtschaftsfläche nach §5, Abs. 2, Nr. 9a.</small> | Landwirtschaft, Wald und Grün | Punkt, Linie, Fläche | 2.0.0 |
    | `FP_WaldFlaeche`<br><small>Darstellung von Waldflächen nach §5, Abs. 2, Nr. 9b,</small> | Landwirtschaft, Wald und Grün | Punkt, Linie, Fläche | 2.0.0 |
    | `FP_AnpassungKlimawandel`<br><small>Anlagen, Einrichtungen und sonstige Maßnahmen, die der Anpassung an den Klimawandel dienen nach §5 Abs.2 Nr.2c BauGB.</small> | Naturschutz | Punkt, Linie, Fläche | 2.14.0 |
    | `FP_AusgleichsFlaeche`<br><small>Flächen und Maßnahmen zum Ausgleich gemäß § 5, Abs. 2a BauBG.</small> | Naturschutz | Punkt, Linie, Fläche | 2.14.0 |
    | `FP_SchutzPflegeEntwicklung`<br><small>Umgrenzung von Flächen für Maßnahmen zum Schutz, zur Pflege und zur Entwicklung von Natur und Landschaft (§5 Abs. 2, Nr. 10 BauGB)</small> | Naturschutz | Punkt, Linie, Fläche | 2.6.0 |
    | `FP_DarstellungNachLandesrecht`<br><small>Inhalt des Flächennutzungsplans, der auf einer spezifischen Rechtsverordnung eines Bundeslandes beruht.</small> | Sonstiges | Punkt, Linie, Fläche | 2.14.0 |
    | `FP_FlaecheOhneDarstellung`<br><small>Fläche, für die keine geplante Nutzung angegben werden kann</small> | Sonstiges | Fläche | 2.13.0 |
    | `FP_GenerischesObjekt`<br><small>Klasse zur Modellierung aller Inhalte des FPlans, die durch keine spezifische XPlanung-Klasse repräsentiert werden können.</small> | Sonstiges | Punkt, Linie, Fläche | 2.3.0 |
    | `FP_Kennzeichnung`<br><small>Kennzeichnung gemäß §5 Abs. 3 BauGB.</small> | Sonstiges | Punkt, Linie, Fläche | 2.6.0 |
    | `FP_Nutzungsbeschraenkung`<br><small>Umgrenzungen von Flächen für Nutzungsbeschränkungen oder für Vorkehrungen zum Schutz gegen schädliche Umwelteinwirkungen im Sinne des Bundes-Immissionsschutzgesetzes (§ 5, Abs. 2 …</small> | Sonstiges | Punkt, Linie, Fläche | 2.13.0 |
    | `FP_PrivilegiertesVorhaben`<br><small>Standorte für privilegierte Außenbereichsvorhaben und für sonstige Anlagen in Außenbereichen gem. § 35 Abs. 1 und 2 BauGB.</small> | Sonstiges | Punkt, Linie, Fläche | 2.8.0 |
    | `FP_TextAbschnittFlaeche`<br><small>Bereich, in dem bestimmte Textliche Darstellungen gültig sind, die über die Relation "refTextInhalt" (Basisklasse XP_Objekt) spezifiziert werden.</small> | Sonstiges | Fläche | 2.14.0 |
    | `FP_UnverbindlicheVormerkung`<br><small>Unverbindliche Vormerkung späterer Planungsabsichten</small> | Sonstiges | Punkt, Linie, Fläche | 2.14.0 |
    | `FP_VorbehalteFlaeche`<br><small>Flächen auf denen bestimmte Vorbehalte wirksam sind.</small> | Sonstiges | Fläche | 2.14.0 |
    | `FP_VerEntsorgung`<br><small>Flächen für Versorgungsanlagen, für die Abfallentsorgung und Abwasserbeseitigung sowie für Ablagerungen (§5, Abs. 2, Nr. 4 BauGB).</small> | Ver- und Entsorgung | Punkt, Linie, Fläche | 2.4.0 |
    | `FP_ZentralerVersorgungsbereich`<br><small>Darstellung nach § 5 Abs. 2 Nr. 2d (Ausstattung des Gemeindegebietes mit zentralen Versorgungsbereichen).</small> | Ver- und Entsorgung | Fläche | 2.14.0 |

    **Landschaftsplan**
    { .object-types__group }

    | Objektart | Fachschema-Paket | Geometrie | Verfügbar seit |
    |-----------|------------------|-----------|:--------------:|
    | `LP_BiotopverbundBiotopvernetzung`<br><small>Flächen und Elemente für Biotopverbund und Biotopvernetzung.</small> | Planinhalte Landschaftsplanung | Punkt, Linie, Fläche | 2.9.0 |
    | `LP_Eingriffsregelung`<br><small>Planungsaussagen mit Bezug zur Eingriffsregelung und der Bewältigung von Eingriffsfolgen.</small> | Planinhalte Landschaftsplanung | Punkt, Linie, Fläche | 2.9.0 |
    | `LP_SchutzBestimmterTeileVonNaturUndLandschaft`<br><small>Schutzgebietskategorien gemäß Kapitel 4 BNatSchG „Schutz bestimmter Teile von Natur und Landschaft“.</small> | Schutzgebiete und Bestandteile nach Naturschutzrecht | Punkt, Linie, Fläche | 2.9.0 |
    | `LP_GenerischesObjekt`<br><small>Klasse zur Modellierung aller Inhalte des Landschaftsplans, die durch keine spezifische XPlanung-Klasse repräsentiert werden können.</small> | Sonstiges | Punkt, Linie, Fläche | 2.9.0 |
    | `LP_TextAbschnittObjekt`<br><small>Bereich, in dem bestimmte textliche Festsetzungen gültig sind, die über die Relation "refTextInhalt" (Basisklasse XP_Objekt) spezifiziert werden.</small> | Sonstiges | Punkt, Linie, Fläche | 2.9.0 |
    | `LP_ZieleErfordernisseMassnahmen`<br><small>Ziele, Erfordernisse und Maßnahmen für Naturschutz und Landschaftspflege gem. Kapitel 2 BNatSchG.</small> | Ziele, Erfordernisse, Maßnahmen | Punkt, Linie, Fläche | 2.9.0 |

    **Sonstige Planwerke**
    { .object-types__group }

    | Objektart | Fachschema-Paket | Geometrie | Verfügbar seit |
    |-----------|------------------|-----------|:--------------:|
    | `SO_Baubeschraenkung`<br><small>Bereich, in denen Verbote oder Beschränkungen für die Errichtung baulicher Anlagen bestehen</small> | Nachrichtliche Übernahmen | Punkt, Linie, Fläche | 2.14.0 |
    | `SO_Bodenschutzrecht`<br><small>Festlegung nach Bodenschutzrecht.</small> | Nachrichtliche Übernahmen | Punkt, Linie, Fläche | 2.10.0 |
    | `SO_Denkmalschutzrecht`<br><small>Festlegung nach Denkmalschutzrecht</small> | Nachrichtliche Übernahmen | Punkt, Linie, Fläche | 2.0.0 |
    | `SO_Forstrecht`<br><small>Festlegung nach Forstrecht</small> | Nachrichtliche Übernahmen | Punkt, Linie, Fläche | 2.14.0 |
    | `SO_Gebiet`<br><small>Umgrenzung eines sonstigen Gebietes nach BauGB</small> | Nachrichtliche Übernahmen | Fläche | 2.14.0 |
    | `SO_Gewaesser`<br><small>Planartübergreifende Klasse zur Abbildung von Gewässern</small> | Nachrichtliche Übernahmen | Punkt, Linie, Fläche | 2.0.0 |
    | `SO_Luftverkehrsrecht`<br><small>Festlegung nach Luftverkehrsrecht.</small> | Nachrichtliche Übernahmen | Punkt, Linie, Fläche | 2.3.0 |
    | `SO_Schienenverkehrsrecht`<br><small>Festlegung nach Schienenverkehrsrecht.</small> | Nachrichtliche Übernahmen | Punkt, Linie, Fläche | 2.0.0 |
    | `SO_SonstigesRecht`<br><small>Sonstige Festlegung.</small> | Nachrichtliche Übernahmen | Punkt, Linie, Fläche | 2.3.0 |
    | `SO_Strassenverkehr`<br><small>Verkehrsfläche besonderer Zweckbestimmung (§ 9 Abs. 1 Nr. 11 und Abs. 6 BauGB), Darstellung von Flächen für den überörtlichen Verkehr und für die örtlichen Hauptverkehrszüge ( §5 …</small> | Nachrichtliche Übernahmen | Punkt, Linie, Fläche | 2.0.0 |
    | `SO_Wasserrecht`<br><small>Festlegung nach Wasserhaushaltsgesetz (WHG)</small> | Nachrichtliche Übernahmen | Punkt, Linie, Fläche | 2.8.0 |
    | `SO_Wasserwirtschaft`<br><small>Flächen für die Wasserwirtschaft, sowie Flächen für Hochwasserschutzanlagen und für die Regelung des Wasserabflusses (§9 Abs. 1 Nr. 16a und 16b BauGB, §5 Abs. 2 Nr. 7 BauGB).</small> | Nachrichtliche Übernahmen | Punkt, Linie, Fläche | 2.0.0 |
    | `SO_SchutzgebietWasserrecht`<br><small>Schutzgebiet nach WasserSchutzGesetz (WSG) bzw. HeilQuellenSchutzGesetz (HQSG).</small> | Schutzgebiete | Fläche | 2.0.0 |
    | `SO_Gelaendemorphologie`<br><small>Das Landschaftsbild prägende Geländestruktur</small> | Sonstiges | Punkt, Linie, Fläche | 2.14.0 |
    | `SO_Grenze`<br><small>Grenze einer Verwaltungseinheit oder sonstige Grenze in raumbezogenen Plänen.</small> | Sonstiges | Linie | 2.14.0 |

=== "XPlanung 5.3"

    **Bebauungsplan**
    { .object-types__group }

    | Objektart | Fachschema-Paket | Geometrie | Verfügbar seit |
    |-----------|------------------|-----------|:--------------:|
    | `BP_AbgrabungsFlaeche`<br><small>Flächen für Aufschüttungen, Abgrabungen oder für die Gewinnung von Bodenschätzen (§9, Abs. 1, Nr. 17 BauGB)).</small> | Aufschüttung, Abgrabung, Bodenschätze | Fläche | 2.3.0 |
    | `BP_AufschuettungsFlaeche`<br><small>Flächen für Aufschüttungen, Abgrabungen oder für die Gewinnung von Bodenschätzen (§ 9 Abs. 1 Nr. 17 und Abs. 6 BauGB).</small> | Aufschüttung, Abgrabung, Bodenschätze | Fläche | 2.3.0 |
    | `BP_AbstandsFlaeche`<br><small>Festsetzung eines vom Bauordnungsrecht abweichenden Maßes der Tiefe der Abstandsfläche gemäß § 9 Abs 1. Nr. 2a BauGB</small> | Bebauung | Fläche | 2.14.0 |
    | `BP_AbweichungVonBaugrenze`<br><small>Linienhafte Festlegung des Umfangs der Abweichung von der Baugrenze (§23 Abs. 3 Satz 3 BauNVO).</small> | Bebauung | Linie | 2.14.0 |
    | `BP_AbweichungVonUeberbaubererGrundstuecksFlaeche`<br><small>Flächenhafte Festlegung des Umfangs der Abweichung von der überbaubaren Grundstücksfläche (§23 Abs. 3 Satz 3 BauNVO).</small> | Bebauung | Fläche | 2.14.0 |
    | `BP_BaugebietsTeilFlaeche`<br><small>Teil eines Baugebiets mit einheitlicher Art der baulichen Nutzung.</small> | Bebauung | Fläche | 1.2.0 |
    | `BP_BauGrenze`<br><small>Festsetzung einer Baugrenze (§9 Abs. 1 Nr. 2 BauGB, §22 und 23 BauNVO).</small> | Bebauung | Linie | 1.2.0 |
    | `BP_BauLinie`<br><small>Festsetzung einer Baulinie (§9 Abs. 1 Nr. 2 BauGB, §22 und 23 BauNVO).</small> | Bebauung | Linie | 1.4.0 |
    | `BP_BesondererNutzungszweckFlaeche`<br><small>Festsetzung einer Fläche mit besonderem Nutzungszweck, der durch besondere städtebauliche Gründe erfordert wird (§9 Abs. 1 Nr. 9 BauGB.)</small> | Bebauung | Fläche | 1.4.0 |
    | `BP_GebaeudeFlaeche`<br><small>Grundrissfläche eines existierenden Gebäudes</small> | Bebauung | Fläche | 2.14.0 |
    | `BP_GemeinschaftsanlagenFlaeche`<br><small>Fläche für Gemeinschaftsanlagen für bestimmte räumliche Bereiche wie Kinderspielplätze, Freizeiteinrichtungen, Stellplätze und Garagen (§ 9 Abs. 1 Nr. 22 BauGB)</small> | Bebauung | Fläche | 2.14.0 |
    | `BP_NebenanlagenAusschlussFlaeche`<br><small>Festsetzung einer Fläche für die Einschränkung oder den Ausschluss von Nebenanlagen nach §14 Absatz 1 Satz 3 BauNVO.</small> | Bebauung | Fläche | 2.10.0 |
    | `BP_NebenanlagenFlaeche`<br><small>Fläche für Nebenanlagen, die auf Grund anderer Vorschriften für die Nutzung von Grundstücken erforderlich sind, wie Spiel-, Freizeit- und Erholungsflächen sowie die Fläche für …</small> | Bebauung | Fläche | 2.3.0 |
    | `BP_NichtUeberbaubareGrundstuecksflaeche`<br><small>Festlegung der nicht-überbaubaren Grundstücksfläche</small> | Bebauung | Fläche | 2.14.0 |
    | `BP_PersGruppenBestimmteFlaeche`<br><small>Fläche, auf denen ganz oder teilweise nur Wohngebäude errichtet werden dürfen, die für Personengruppen mit besonderem Wohnbedarf bestimmt sind (§9, Abs. 1, Nr. 8 BauGB)</small> | Bebauung | Fläche | 2.14.0 |
    | `BP_RegelungVergnuegungsstaetten`<br><small>Festsetzung nach §9 Abs. 2b BauGB (Zulässigkeit von Vergnügungsstätten).</small> | Bebauung | Fläche | 2.14.0 |
    | `BP_SpezielleBauweise`<br><small>Festsetzung der speziellen Bauweise / baulichen Besonderheit eines Gebäudes oder Bauwerks.</small> | Bebauung | Fläche | 2.14.0 |
    | `BP_UeberbaubareGrundstuecksFlaeche`<br><small>Festsetzung der überbaubaren Grundstücksfläche (§9, Abs. 1, Nr. 2 BauGB).</small> | Bebauung | Fläche | 2.5.0 |
    | `BP_GemeinbedarfsFlaeche`<br><small>Einrichtungen und Anlagen zur Versorgung mit Gütern und Dienstleistungen des öffentlichen und privaten Bereichs, hier Flächen für den Gemeindebedarf (§9, Abs. 1, Nr.5 und Abs. 6 …</small> | Gemeinbedarf, Spiel- und Sportanlagen | Fläche | 1.4.0 |
    | `BP_SpielSportanlagenFlaeche`<br><small>Einrichtungen und Anlagen zur Versorgung mit Gütern und Dienstleistungen des öffentlichen und privaten Bereichs, hier Flächen für Sport- und Spielanlagen (§9, Abs. 1, Nr. 5 und …</small> | Gemeinbedarf, Spiel- und Sportanlagen | Fläche | 1.4.0 |
    | `BP_GruenFlaeche`<br><small>Festsetzungen von öffentlichen und privaten Grünflächen (§ 9, Abs. 1, Nr. 15 BauGB).</small> | Landwirtschaft, Wald- und Grünflächen | Fläche | 1.4.0 |
    | `BP_KleintierhaltungFlaeche`<br><small>Fläche für die Errichtung von Anlagen für die Kleintierhaltung wie Ausstellungs- und Zuchtanlagen, Zwinger, Koppeln und dergleichen (§ 9 Abs. 1 Nr. 19 BauGB).</small> | Landwirtschaft, Wald- und Grünflächen | Fläche | 2.14.0 |
    | `BP_LandwirtschaftsFlaeche`<br><small>Festsetzungen für die Landwirtschaft (§ 9, Abs. 1, Nr. 18a BauGB)</small> | Landwirtschaft, Wald- und Grünflächen | Fläche | 1.4.0 |
    | `BP_WaldFlaeche`<br><small>Festsetzung von Waldflächen (§ 9, Abs. 1, Nr. 18b BauGB).</small> | Landwirtschaft, Wald- und Grünflächen | Fläche | 1.4.0 |
    | `BP_RichtungssektorGrenze`<br><small>Linienhafte Repräsentation einer Richtungssektor-Grenze</small> | Lärm | Linie | 2.14.0 |
    | `BP_ZusatzkontingentLaerm`<br><small>Parametrische Spezifikation von zusätzlichen Lärmemissionskontingenten für einzelne Richtungssektoren (DIN 45691, Anhang 2).</small> | Lärm | Punkt | 2.14.0 |
    | `BP_ZusatzkontingentLaermFlaeche`<br><small>Flächenhafte Spezifikation von zusätzlichen Lärmemissionskontingenten für einzelne Richtungssektoren (DIN 45691, Anhang 2).</small> | Lärm | Fläche | 2.14.0 |
    | `BP_AnpflanzungBindungErhaltung`<br><small>Festsetzung des Anpflanzens von Bäumen, Sträuchern und sonstigen Bepflanzungen; Festsetzung von Bindungen für Bepflanzungen und für die Erhaltung von Bäumen, Sträuchern und …</small> | Naturschutz, Landschaftsbild, Naturhaushalt | Punkt, Linie, Fläche | 1.4.0 |
    | `BP_AusgleichsFlaeche`<br><small>Festsetzung einer Fläche zum Ausgleich im Sinne des § 1a Abs.3 und §9 Abs. 1a BauGB.</small> | Naturschutz, Landschaftsbild, Naturhaushalt | Fläche | 2.14.0 |
    | `BP_AusgleichsMassnahme`<br><small>Festsetzung einer Einzelmaßnahme zum Ausgleich im Sinne des § 1a Abs.3 und §9 Abs. 1a BauGB.</small> | Naturschutz, Landschaftsbild, Naturhaushalt | Punkt, Linie, Fläche | 2.14.0 |
    | `BP_EingriffsBereich`<br><small>Bestimmt einen Bereich, in dem ein Eingriff nach dem Naturschutzrecht zugelassen wird, der durch geeignete Flächen oder Maßnahmen ausgeglichen werden muss.</small> | Naturschutz, Landschaftsbild, Naturhaushalt | Fläche | 2.14.0 |
    | `BP_SchutzPflegeEntwicklungsFlaeche`<br><small>Umgrenzung von Flächen für Maßnahmen zum Schutz, zur Pflege und zur Entwicklung von Natur und Landschaft (§9 Abs. 1 Nr. 20 und Abs. 4 BauGB)</small> | Naturschutz, Landschaftsbild, Naturhaushalt | Fläche | 1.5.0 |
    | `BP_SchutzPflegeEntwicklungsMassnahme`<br><small>Maßnahmen zum Schutz, zur Pflege und zur Entwicklung von Natur und Landschaft (§9 Abs. 1 Nr. 20 und Abs. 4 BauGB).</small> | Naturschutz, Landschaftsbild, Naturhaushalt | Punkt, Linie, Fläche | 2.15.0 |
    | `BP_AbstandsMass`<br><small>Darstellung von Maßpfeilen oder Maßkreisen in BPlänen, um eine eindeutige Vermassung einzelner Festsetzungen zu erreichen.</small> | Sonstiges | Linie | 2.14.0 |
    | `BP_FestsetzungNachLandesrecht`<br><small>Festsetzung nach § 9 Nr. (4) BauGB.</small> | Sonstiges | Punkt, Linie, Fläche | 2.14.0 |
    | `BP_FreiFlaeche`<br><small>Umgrenzung der Flächen, die von der Bebauung freizuhalten sind, und ihre Nutzung (§ 9 Abs. 1 Nr. 10 BauGB).</small> | Sonstiges | Fläche | 2.14.0 |
    | `BP_GenerischesObjekt`<br><small>Klasse zur Modellierung aller Inhalte des Bebauungsplans,die durch keine andere spezifische XPlanung Klasse repräsentiert werden können.</small> | Sonstiges | Punkt, Linie, Fläche | 2.3.0 |
    | `BP_HoehenMass`<br><small>Festsetzungen nach §9 Abs. 1 Nr. 1 BauGB für übereinanderliegende Geschosse und Ebenen und sonstige Teile baulicher Anlagen (§9 Abs.3 BauGB), sowie Hinweise auf Geländehöhen.</small> | Sonstiges | Punkt, Linie, Fläche | 2.14.0 |
    | `BP_KennzeichnungsFlaeche`<br><small>Flächen für Kennzeichnungen gemäß §9 Abs. 5 BauGB.</small> | Sonstiges | Fläche | 2.4.0 |
    | `BP_NutzungsartenGrenze`<br><small>Abgrenzung unterschiedlicher Nutzung, z.B. von Baugebieten wenn diese nach PlanzVO in der gleichen Farbe dargestellt werden, oder Abgrenzung unterschiedlicher Nutzungsmaße …</small> | Sonstiges | Linie | 2.2.0 |
    | `BP_UnverbindlicheVormerkung`<br><small>Unverbindliche Vormerkung späterer Planungsabsichten.</small> | Sonstiges | Punkt, Linie, Fläche | 2.14.0 |
    | `BP_Veraenderungssperre`<br><small>Ausweisung einer Veränderungssperre, die nicht den gesamten Geltungsbereich des Plans umfasst.</small> | Sonstiges | Fläche | 2.14.0 |
    | `BP_Wegerecht`<br><small>Festsetzung von Flächen, die mit Geh-, Fahr-, und Leitungsrechten zugunsten der Allgemeinheit, eines Erschließungsträgers, oder eines beschränkten Personenkreises belastet sind (§ …</small> | Sonstiges | Punkt, Linie, Fläche | 1.5.0 |
    | `BP_Immissionsschutz`<br><small>Festsetzung einer von der Bebauung freizuhaltenden Schutzfläche und ihre Nutzung, sowie einer Fläche für besondere Anlagen und Vorkehrungen zum Schutz vor schädlichen …</small> | Umwelt | Punkt, Linie, Fläche | 2.3.0 |
    | `BP_TechnischeMassnahmenFlaeche`<br><small>Fläche für technische oder bauliche Maßnahmen nach § 9, Abs. 1, Nr. 23 BauGB.</small> | Umwelt | Fläche | 2.14.0 |
    | `BP_VerEntsorgung`<br><small>Flächen und Leitungen für Versorgungsanlagen, für die Abfallentsorgung und Abwasserbeseitigung sowie für Ablagerungen (§9 Abs. 1, Nr. 12, 14 und Abs. 6 BauGB)</small> | Ver- und Entsorgung | Punkt, Linie, Fläche | 1.4.0 |
    | `BP_ZentralerVersorgungsbereich`<br><small>Zentraler Versorgungsbereich gem. § 9 Abs. 2a BauGB</small> | Ver- und Entsorgung | Fläche | 2.14.0 |
    | `BP_BereichOhneEinAusfahrtLinie`<br><small>Bereich ohne Ein- und Ausfahrt (§ 9 Abs. 1 Nr. 11 und Abs. 6 BauGB).</small> | Verkehr | Linie | 2.2.0 |
    | `BP_EinfahrtPunkt`<br><small>Punktförmig abgebildete Einfahrt (§9 Abs. 1 Nr. 11 und Abs. 6 BauGB).</small> | Verkehr | Punkt | 2.2.0 |
    | `BP_EinfahrtsbereichLinie`<br><small>Linienhaft modellierter Einfahrtsbereich (§9 Abs. 1 Nr. 11 und Abs. 6 BauGB).</small> | Verkehr | Linie | 2.14.0 |
    | `BP_StrassenbegrenzungsLinie`<br><small>Straßenbegrenzungslinie (§ 9 Abs. 1 Nr. 11 und Abs. 6 BauGB) . Durch die Digitalisierungsreihenfolge der Linienstützpunkte muss sichergestellt sein, dass die abzugrenzende …</small> | Verkehr | Linie | 1.4.0 |
    | `BP_StrassenVerkehrsFlaeche`<br><small>Strassenverkehrsfläche (§ 9 Abs. 1 Nr. 11 und Abs. 6 BauGB) .</small> | Verkehr | Fläche | 1.4.0 |
    | `BP_VerkehrsflaecheBesondererZweckbestimmung`<br><small>Verkehrsfläche besonderer Zweckbestimmung (§ 9 Abs. 1 Nr. 11 und Abs. 6 BauGB).</small> | Verkehr | Punkt, Linie, Fläche | 1.4.0 |
    | `BP_GewaesserFlaeche`<br><small>Festsetzung neuer Wasserflächen nach §9 Abs. 1 Nr. 16a BauGB. Diese Klasse wird in der nächsten Hauptversion des Standards eventuell wegfallen und durch SO_Gewaesser ersetzt …</small> | Wasser | Fläche | 1.4.0 |
    | `BP_WasserwirtschaftsFlaeche`<br><small>Flächen für die Wasserwirtschaft (§9 Abs. 1 Nr. 16a BauGB), sowie Flächen für Hochwasserschutz-anlagen und für die Regelung des Wasserabflusses (§9 Abs. 1 Nr. 16b BauGB).</small> | Wasser | Fläche | 2.13.0 |

    **Flächennutzungsplan**
    { .object-types__group }

    | Objektart | Fachschema-Paket | Geometrie | Verfügbar seit |
    |-----------|------------------|-----------|:--------------:|
    | `FP_Abgrabung`<br><small>Flächen für Aufschüttungen, Abgrabungen oder für die Gewinnung von Bodenschätzen (§5, Abs. 2, Nr. 8 BauGB).</small> | Aufschüttung, Abgrabung, Bodenschätze | Punkt, Linie, Fläche | 2.6.0 |
    | `FP_Aufschuettung`<br><small>Flächen für Aufschüttungen, Abgrabungen oder für die Gewinnung von Bodenschätzen (§5, Abs. 2, Nr. 8 BauGB).</small> | Aufschüttung, Abgrabung, Bodenschätze | Punkt, Linie, Fläche | 2.6.0 |
    | `FP_BebauungsFlaeche`<br><small>Darstellung einer für die Bebauung vorgesehenen Fläche (§ 5, Abs. 2, Nr. 1 BauGB).</small> | Bebauung | Fläche | 1.7.0 |
    | `FP_KeineZentrAbwasserBeseitigungFlaeche`<br><small>Baufläche, für die eine zentrale Abwasserbeseitigung nicht vorgesehen ist (§ 5, Abs. 2, Nr. 1 BauGB).</small> | Bebauung | Fläche | 2.14.0 |
    | `FP_Gemeinbedarf`<br><small>Darstellung von Flächen für den Gemeinbedarf nach § 5, Abs. 2, Nr. 2 BauGB.</small> | Gemeinbedarf | Punkt, Linie, Fläche | 1.7.0 |
    | `FP_SpielSportanlage`<br><small>Darstellung von Flächen für Spiel- und Sportanlagen nach §5, Abs. 2, Nr. 2 BauGB.</small> | Gemeinbedarf | Punkt, Linie, Fläche | 1.7.0 |
    | `FP_Gruen`<br><small>Darstellung einer Grünfläche nach § 5, Abs. 2, Nr. 5 BauGB,</small> | Landwirtschaft, Wald und Grün | Punkt, Linie, Fläche | 1.7.0 |
    | `FP_Landwirtschaft`<br><small>Darstellung einer Landwirtschaftsfläche nach §5, Abs. 2, Nr. 9a.</small> | Landwirtschaft, Wald und Grün | Punkt, Linie, Fläche | 1.7.0 |
    | `FP_WaldFlaeche`<br><small>Darstellung von Waldflächen nach §5, Abs. 2, Nr. 9b,</small> | Landwirtschaft, Wald und Grün | Punkt, Linie, Fläche | 1.7.0 |
    | `FP_AnpassungKlimawandel`<br><small>Anlagen, Einrichtungen und sonstige Maßnahmen, die der Anpassung an den Klimawandel dienen nach §5 Abs.2 Nr.2c BauGB.</small> | Naturschutz | Punkt, Linie, Fläche | 2.14.0 |
    | `FP_AusgleichsFlaeche`<br><small>Flächen und Maßnahmen zum Ausgleich gemäß § 5, Abs. 2a BauBG.</small> | Naturschutz | Punkt, Linie, Fläche | 2.14.0 |
    | `FP_SchutzPflegeEntwicklung`<br><small>Umgrenzung von Flächen für Maßnahmen zum Schutz, zur Pflege und zur Entwicklung von Natur und Landschaft (§5 Abs. 2, Nr. 10 BauGB)</small> | Naturschutz | Punkt, Linie, Fläche | 2.6.0 |
    | `FP_DarstellungNachLandesrecht`<br><small>Inhalt des Flächennutzungsplans, der auf einer spezifischen Rechtsverordnung eines Bundeslandes beruht.</small> | Sonstiges | Punkt, Linie, Fläche | 2.14.0 |
    | `FP_FlaecheOhneDarstellung`<br><small>Fläche, für die keine geplante Nutzung angegben werden kann</small> | Sonstiges | Fläche | 2.13.0 |
    | `FP_GenerischesObjekt`<br><small>Klasse zur Modellierung aller Inhalte des FPlans, die durch keine spezifische XPlanung-Klasse repräsentiert werden können.</small> | Sonstiges | Punkt, Linie, Fläche | 2.3.0 |
    | `FP_Kennzeichnung`<br><small>Kennzeichnung gemäß §5 Abs. 3 BauGB.</small> | Sonstiges | Punkt, Linie, Fläche | 2.6.0 |
    | `FP_NutzungsbeschraenkungsFlaeche`<br><small>Umgrenzungen der Flächen für besondere Anlagen und Vorkehrungen zum Schutz vor schädlichen Umwelteinwirkungen im Sinne des Bundes- Immissionsschutzgesetzes (§ 5, Abs. 2, Nr. 6 …</small> | Sonstiges | Fläche | 2.13.0 |
    | `FP_PrivilegiertesVorhaben`<br><small>Standorte für privilegierte Außenbereichsvorhaben und für sonstige Anlagen in Außenbereichen gem. § 35 Abs. 1 und 2 BauGB.</small> | Sonstiges | Punkt, Linie, Fläche | 2.8.0 |
    | `FP_TextlicheDarstellungsFlaeche`<br><small>Bereich, in dem bestimmte Textliche Darstellungen gültig sind, die über die Relation "refTextInhalt" (Basisklasse FP_Objekt) spezifiziert werden.</small> | Sonstiges | Fläche | 2.14.0 |
    | `FP_UnverbindlicheVormerkung`<br><small>Unverbindliche Vormerkung späterer Planungsabsichten</small> | Sonstiges | Punkt, Linie, Fläche | 2.14.0 |
    | `FP_VorbehalteFlaeche`<br><small>Flächen auf denen bestimmte Vorbehalte wirksam sind.</small> | Sonstiges | Fläche | 2.14.0 |
    | `FP_VerEntsorgung`<br><small>Flächen für Versorgungsanlagen, für die Abfallentsorgung und Abwasserbeseitigung sowie für Ablagerungen (§5, Abs. 2, Nr. 4 BauGB).</small> | Ver- und Entsorgung | Punkt, Linie, Fläche | 2.4.0 |
    | `FP_ZentralerVersorgungsbereich`<br><small>Darstellung nach § 5 Abs. 2 Nr. 2d (Ausstattung des Gemeindegebietes mit zentralen Versorgungsbereichen).</small> | Ver- und Entsorgung | Fläche | 2.14.0 |
    | `FP_Strassenverkehr`<br><small>Darstellung von Flächen für den überörtlichen Verkehr und für die örtlichen Hauptverkehrszüge ( §5, Abs. 2, Nr. 3 BauGB).</small> | Verkehr | Punkt, Linie, Fläche | 1.7.0 |
    | `FP_Gewaesser`<br><small>Darstellung von Wasserflächen nach §5, Abs. 2, Nr. 7 BauGB. Diese Klasse wird in der nächsten Hauptversion des Standards eventuell wegfallen und durch SO_Gewaesser ersetzt werden.</small> | Wasser | Fläche | 1.7.0 |
    | `FP_Wasserwirtschaft`<br><small>Die für die Wasserwirtschaft vorgesehenen Flächen sowie Flächen, die im Interesse des Hochwasserschutzes und der Regelung des Wasserabflusses freizuhalten sind (§5 Abs. 2 Nr. 7 …</small> | Wasser | Punkt, Linie, Fläche | 2.10.0 |

    **Sonstige Planwerke**
    { .object-types__group }

    | Objektart | Fachschema-Paket | Geometrie | Verfügbar seit |
    |-----------|------------------|-----------|:--------------:|
    | `SO_Bauverbotszone`<br><small>Bereich, in denen Verbote oder Beschränkungen für die Errichtung baulicher Anlagen bestehen</small> | Nachrichtliche Übernahmen | Punkt, Linie, Fläche | 2.14.0 |
    | `SO_Bodenschutzrecht`<br><small>Festlegung nach Bodenschutzrecht.</small> | Nachrichtliche Übernahmen | Punkt, Linie, Fläche | 2.10.0 |
    | `SO_Denkmalschutzrecht`<br><small>Festlegung nach Denkmalschutzrecht</small> | Nachrichtliche Übernahmen | Punkt, Linie, Fläche | 1.8.0 |
    | `SO_Forstrecht`<br><small>Festlegung nach Forstrecht</small> | Nachrichtliche Übernahmen | Punkt, Linie, Fläche | 2.14.0 |
    | `SO_Gebiet`<br><small>Umgrenzung eines sonstigen Gebietes nach BauGB</small> | Nachrichtliche Übernahmen | Fläche | 2.14.0 |
    | `SO_Gewaesser`<br><small>Abbildung eines bestehenden Gewässers</small> | Nachrichtliche Übernahmen | Punkt, Linie, Fläche | 2.0.0 |
    | `SO_Luftverkehrsrecht`<br><small>Festlegung nach Luftverkehrsrecht.</small> | Nachrichtliche Übernahmen | Punkt, Linie, Fläche | 2.3.0 |
    | `SO_Schienenverkehrsrecht`<br><small>Festlegung nach Schienenverkehrsrecht.</small> | Nachrichtliche Übernahmen | Punkt, Linie, Fläche | 1.8.0 |
    | `SO_SonstigesRecht`<br><small>Sonstige Festlegung.</small> | Nachrichtliche Übernahmen | Punkt, Linie, Fläche | 2.3.0 |
    | `SO_Strassenverkehrsrecht`<br><small>Festlegung nach Straßenverkehrsrecht.</small> | Nachrichtliche Übernahmen | Punkt, Linie, Fläche | 2.8.0 |
    | `SO_Wasserrecht`<br><small>Festlegung nach Wasserhaushaltsgesetz (WHG)</small> | Nachrichtliche Übernahmen | Punkt, Linie, Fläche | 2.8.0 |
    | `SO_SchutzgebietNaturschutzrecht`<br><small>Schutzgebiet nach Naturschutzrecht.</small> | Schutzgebiete | Punkt, Linie, Fläche | 2.8.0 |
    | `SO_SchutzgebietSonstigesRecht`<br><small>Sonstige Schutzgebiete nach unterschiedlichen rechtlichen Bestimmungen.</small> | Schutzgebiete | Punkt, Linie, Fläche | 2.14.0 |
    | `SO_SchutzgebietWasserrecht`<br><small>Schutzgebiet nach WasserSchutzGesetz (WSG) bzw. HeilQuellenSchutzGesetz (HQSG).</small> | Schutzgebiete | Fläche | 1.8.0 |
    | `SO_Gelaendemorphologie`<br><small>Das Landschaftsbild prägende Geländestruktur</small> | Sonstiges | Punkt, Linie, Fläche | 2.14.0 |
    | `SO_Grenze`<br><small>Grenze einer Verwaltungseinheit oder sonstige Grenze in raumbezogenen Plänen.</small> | Sonstiges | Linie | 2.14.0 |

</div>
