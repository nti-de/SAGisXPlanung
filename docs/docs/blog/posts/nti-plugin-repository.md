---
date: 2026-11-19
slug: nti-plugin-repository
authors:
  - jwilhelm
categories:
  - Installation
  - Updates
links:
  - Installation: setup/install.md
  - Update einer Installation: setup/update.md
---

# NTI Plugin-Repository für die Vollversion

Die Vollversion von SAGis XPlanung steht ab sofort im [NTI Plugin-Repository](https://qgisplugins.sagisweb.de) zur Verfügung. Das Repository wird
einmalig in QGIS eingebunden; danach wird SAGis XPlanung wie andere Erweiterungen über den Erweiterungsmanager
installiert und aktualisiert.

<!-- more -->

## Bisheriges Verfahren

Bisher wurde die Vollversion als Plugin-Datei bereitgestellt. Für jedes Update erhielten Kunden eine E-Mail mit einem
Downloadlink und installierten die ZIP-Datei anschließend im Erweiterungsmanager über **Aus ZIP installieren**.

## NTI Plugin-Repository

QGIS kann neben dem offiziellen QGIS Plugin Repository weitere Repositorys einbinden. Unter
`https://qgisplugins.sagisweb.de` stellt NTI die Vollversion von SAGis XPlanung in einem eigenen Repository bereit.
Der Zugang erfolgt mit Zugangsdaten, die Sie von NTI erhalten.

## Vorteile

<div class="grid cards" markdown>

-   :material-bell-ring-outline:{ .lg .middle }

    **Update-Benachrichtigungen**

    ---

    QGIS prüft beim Start, ob neue Versionen verfügbar sind, und zeigt verfügbare Updates an.

-   :material-cursor-default-click-outline:{ .lg .middle }

    **Installation und Update im Erweiterungsmanager**

    ---

    Installation und Updates erfolgen direkt im Erweiterungsmanager. ZIP-Dateien müssen nicht mehr heruntergeladen
    und ausgewählt werden.

</div>

## Einrichtung

Die Einrichtung des Repositorys in QGIS ist auf der Seite des Repositorys Schritt für Schritt mit Screenshots
beschrieben.

[:material-open-in-new: Anleitung zum NTI Plugin-Repository](https://qgisplugins.sagisweb.de/Instructions){ .md-button .md-button--primary }

Eine bestehende Installation aus einer Plugin-Datei muss vorher nicht entfernt werden; Einstellungen, Konfigurationen
und Daten bleiben erhalten. Updates sind unter [Update einer Installation](../../setup/update.md) beschrieben.

Bei einem Wechsel der Haupt- oder Nebenversion ist weiterhin ein
[Datenbank-Upgrade](../../setup/update.md#datenbank-upgrade-durchfuhren) erforderlich.

Bei Fragen zum Zugang wenden Sie sich an [support-de@nti-group.com](mailto:support-de@nti-group.com).
