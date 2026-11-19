---
hide:
  - path
---

# Installation und Einrichtung

Die Einrichtung von SAGis XPlanung setzt folgende Installationen voraus:

- **QGIS** (> 3.34, mind. Python-Version 3.12)
- **PostgreSQL** (> 12) mit Erweiterung **PostGIS** (> 3.4)

Zusätzlich wird eine Internetverbindung für das Laden einiger Komponenten der Anwendung bei der Installation benötigt.

Die Einrichtung erfolgt in drei Schritten:

<div class="grid cards" markdown>

-   :material-database-outline:{ .lg .middle }

    **1. PostgreSQL und PostGIS installieren**

    ---

    Datenbankserver installieren, auf dem SAGis XPlanung die Pläne speichert. Entfällt, wenn bereits ein
    PostgreSQL-Server mit PostGIS zur Verfügung steht.

    [:octicons-arrow-right-24: PostgreSQL und PostGIS installieren](database-setup.md#postgresql-und-postgis-installieren)

-   :material-puzzle-outline:{ .lg .middle }

    **2. Plugin installieren**

    ---

    SAGis XPlanung über den Erweiterungsmanager von QGIS installieren.

    [:octicons-arrow-right-24: Community-Version](install.md#installation-aus-qgis-plugin-repository)<br>
    [:octicons-arrow-right-24: Vollversion](install.md#installation-aus-nti-plugin-repository)

-   :material-database-cog-outline:{ .lg .middle }

    **3. Datenquelle einrichten**

    ---

    XPlan-Datenbank anlegen und als Datenquelle in SAGis XPlanung festlegen.

    [:octicons-arrow-right-24: Datenquelle einrichten](database-setup.md#datenquelle-in-sagis-xplanung-einrichten)

</div>
