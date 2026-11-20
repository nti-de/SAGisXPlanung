---
title: Update von SAGis XPlanung
---

# Update einer bestehenden Installation

!!! warning "Wichtiger Hinweis für Kunden der Vollversion"
    Haben Sie das [NTI Plugin-Repository](install.md#installation-aus-nti-plugin-repository) eingebunden, erhalten
    Sie Updates der Vollversion direkt im Erweiterungsmanager von QGIS und können sie dort bedenkenlos installieren.

    Ohne das NTI Plugin-Repository bietet QGIS Updates nur aus dem offiziellen QGIS Plugin Repository an. Diese Updates
    dürfen Sie **nicht** installieren, da dabei die bestehende Lizenz durch die Community-Version überschrieben wird.
    Installieren Sie Updates in diesem Fall ausschließlich über eine von NTI bereitgestellte Plugin-Datei.
    Sollten Sie dennoch versehentlich ein Update ausgeführt haben, [kontaktieren](../general/support.md) Sie uns.


!!! warning "Backup empfohlen"
    Vor der Durchführung eines Updates empfehlen wir ausdrücklich die Erstellung eines vollständigen Backups der XPlan-Datenbank.


---

## Plugin-Update installieren
<div><span class="full-label">Vollversion</span></div>

### Update aus NTI Plugin-Repository (empfohlen)

Ist das [NTI Plugin-Repository](install.md#installation-aus-nti-plugin-repository) eingebunden, prüft QGIS beim
Start, ob eine neue Version verfügbar ist, und weist Sie darauf hin.

1. QGIS öffnen
2. Erweiterungsmanager öffnen:

    ```text
    Erweiterungen → Erweiterungen verwalten und installieren
    ```

3. Option **„Aktualisierbar“** in der Seitenleiste wählen
4. Eintrag **SAGis XPlanung** wählen
5. **„Erweiterung aktualisieren“** wählen

### Update über Plugin-Datei

Ohne NTI Plugin-Repository erhalten Sie nach Bereitstellung eines Updates eine E-Mail mit einem Downloadlink zur
aktuellen Plugin-Version als ZIP-Datei.

1. ZIP-Datei des Plugins über den Freigabelink herunterladen
2. QGIS öffnen
3. Erweiterungsmanager öffnen:

    ```text
    Erweiterungen → Erweiterungen verwalten und installieren
    ```

4. Zum Tab **„Aus ZIP installieren“** wechseln
5. Heruntergeladene ZIP-Datei auswählen
6. Installation starten

### Nach der Installation

Ein vorheriges Entfernen der bestehenden Plugin-Version ist in beiden Fällen nicht erforderlich. Alle Einstellungen, Konfigurationen und Daten bleiben erhalten.

!!! info
    Während der Installation können [zusätzliche Software-Bibliotheken](../general/FAQ.md#python-pakete) aktualisiert werden. Entsprechende Dialoge bitte mit **„Ja“** bestätigen.

Nach Abschluss der Installation muss QGIS einmal neu gestartet werden, damit das Update vollständig angewendet wird.

---

## Aktualisierung der Datenbankstrukturen

Bei Updates zwischen zwei verschiedenen Haupt- oder Nebenversionen ist zusätzlich eine Aktualisierung der Datenbankstrukturen erforderlich.

Beispiel:

- Update von `2.12.x` → `2.13.x` → **Datenbank-Upgrade erforderlich**
- Update von `1.10.x` → `2.0.x` → **Datenbank-Upgrade erforderlich**
- Update von `2.13.1` → `2.13.2` → **kein Datenbank-Upgrade erforderlich**

Grundsätzlich gilt:

> Plugin-Versionen mit unterschiedlichen Nebenversionen können nicht auf derselben Datenbankstruktur arbeiten.

---

## Datenbank-Upgrade durchführen

Nach dem Plugin-Update und dem Neustart von QGIS kann das Datenbank-Upgrade direkt innerhalb von SAGis XPlanung durchgeführt werden.

### Vorgehensweise

1. Einstellungen von SAGis XPlanung öffnen
2. Zum Tab **„Datenbank“** wechseln
3. Button **„Upgrade“** auswählen

![plugin-upgrade.png](../assets/plugin-upgrade.png)

4. Im folgenden Dialog prüfen, ob der Datenbankbenutzer die nötigen Rechte hat, und **„Upgrade starten“** wählen

Vor dem Upgrade prüft SAGis XPlanung, ob der konfigurierte Datenbankbenutzer das Upgrade durchführen darf, und
zeigt das Ergebnis im Dialog an. Fehlen die Rechte, lässt sich das Upgrade nicht starten. Das Upgrade führt die
erforderlichen SQL-Skripte automatisch im Hintergrund aus.

### Benötigte Berechtigungen

Das Upgrade ändert die Struktur der XPlan-Datenbank und gilt damit für **alle Benutzer** dieser Datenbank. Es muss
deshalb nur einmal durchgeführt werden, und zwar mit einem Datenbankbenutzer, der

- Eigentümer (Owner) der Tabellen und Aufzählungstypen der XPlan-Datenbank ist oder Mitglied der Rolle, der sie
  gehören, und
- im Schema der XPlan-Datenbank (in der Regel `public`) neue Tabellen anlegen darf (`CREATE`-Recht).

Ein Superuser erfüllt beide Bedingungen.

!!! warning "Mehrbenutzerumgebungen"
    Arbeiten mehrere Personen mit derselben XPlan-Datenbank, führt die Datenbank-Administration das Upgrade durch,
    z. B. mit dem Benutzer, mit dem die Datenbank angelegt wurde. Alle anderen Benutzer aktualisieren nur das Plugin
    und starten QGIS neu, sobald das Upgrade erfolgt ist. Bis dahin meldet SAGis XPlanung beim Verbindungstest eine
    veraltete Datenbankversion.

    Benutzer ohne ausreichende Rechte sollten das Upgrade **nicht** auslösen, sondern sich an ihre
    Datenbank-Administration wenden.

!!! info "Eigentümer neuer Datenbankobjekte"
    Neu angelegte Datenbankobjekte (z. B. Tabellen oder Sequenzen) werden standardmäßig dem ausführenden
    PostgreSQL-Benutzer als Owner zugewiesen. Dies sollte insbesondere bei Datenbankumgebungen mit rollenbasierten
    Berechtigungs- und Ownership-Konzepten berücksichtigt werden, z. B. indem das Upgrade mit der Rolle ausgeführt
    wird, der auch die bestehenden Tabellen gehören, und neuen Tabellen anschließend die nötigen Rechte für die
    übrigen Benutzer erteilt werden.

<details>
<summary>Alternativ: Upgrade über DB-Administration</summary>
Falls kein geeigneter Datenbankbenutzer innerhalb von QGIS verfügbar ist, kann das Upgrade alternativ auch direkt durch 
einen Datenbankadministrator durchgeführt werden. Hierfür stellen wir auf Anfrage das benötigte SQL-Upgrade-Skript 
separat zur Verfügung. Die Ausführung kann anschließend über PostgreSQL-Administrationswerkzeuge, wie 
pgAdmin, DBeaver, ... erfolgen.

</details>

---

## Community-Version

Nutzer der Community-Version erhalten Updates weiterhin direkt über das QGIS Plugin Repository.
