---
hide:
  - path
---

# Installation des QGIS Plugins

!!! info "Zusätzliche Software-Bibliotheken"
    Bei der ersten Installation lädt SAGis XPlanung [zusätzliche Python-Pakete](../general/FAQ.md#python-pakete)
    nach. Entsprechende Dialoge bitte mit **„Ja“** bestätigen. Dafür wird eine Internetverbindung benötigt.

Nach der Installation des Plugins wird die [Datenquelle eingerichtet](database-setup.md#datenquelle-in-sagis-xplanung-einrichten).

## Installation aus QGIS Plugin Repository
<div><span class="ce-label">Community-Version</span></div>

1. Erweiterungsmanager aufrufen: **Erweiterungen | Erweiterungen verwalten und installieren…**
2. Option **Alle** in der Seitenleiste wählen
3. Im Suchfeld nach **SAGis** suchen und den Eintrag **SAGis XPlanung** wählen
4. **Erweiterung installieren**
    <figure markdown="span">
     ![Plugin Installation QGIS Repository](../assets/official-repo-install.png)
    </figure>


## Installation aus NTI Plugin-Repository { #installation-aus-nti-plugin-repository }
<div><span class="full-label">Vollversion</span></div>

Kunden der Vollversion installieren SAGis XPlanung aus dem NTI Plugin-Repository. Die Zugangsdaten dazu erhalten Sie
von NTI. Ist das Repository einmal eingebunden, weist QGIS automatisch auf neue Versionen hin, und
[Updates](update.md) lassen sich direkt im Erweiterungsmanager installieren.

### Repository hinzufügen

1. Erweiterungsmanager aufrufen: **Erweiterungen | Erweiterungen verwalten und installieren…**
2. Option **Einstellungen** in der Seitenleiste wählen
3. Im Abschnitt **Erweiterungsrepositorien** auf **Hinzufügen…** klicken
4. Folgende Angaben eintragen:

    | Feld | Wert |
    |------|------|
    | Name | `SAGis QGIS Repo` |
    | URL  | `https://qgisplugins.sagisweb.de/download/plugins` |

### Zugangsdaten hinterlegen

1. Neben der Auswahl **Authentifizierung** über die Schaltfläche mit dem Pluszeichen eine neue
   Authentifizierungskonfiguration anlegen
2. Einen beliebigen Namen vergeben, z. B. `SAGis QGIS Repo`
3. Als Methode **Basic authentication** wählen
4. **Benutzername** und **Kennwort** eintragen, die Sie von NTI erhalten haben (bzw. Ihr selbst geändertes Kennwort)
5. Mit **Speichern** bestätigen, die neue Konfiguration in der Auswahl **Authentifizierung** wählen und den Dialog
   mit **OK** schließen

!!! info "Master-Passwort von QGIS"
    Falls Sie die Authentifizierungsdatenbank von QGIS zum ersten Mal verwenden, fragt QGIS nach einem
    Master-Passwort. Mit diesem Passwort werden alle in QGIS gespeicherten Zugangsdaten verschlüsselt.

Ihr Kennwort können Sie im Kundenportal unter [qgisplugins.sagisweb.de](https://qgisplugins.sagisweb.de/Account/Login)
jederzeit ändern oder zurücksetzen. Bitte behandeln Sie Ihre Zugangsdaten vertraulich.

### Erweiterung installieren

1. Prüfen, ob das Repository **SAGis QGIS Repo** in der Liste der Erweiterungsrepositorien aufgeführt und aktiviert
   ist
2. Option **Alle** in der Seitenleiste wählen
3. Im Suchfeld nach **SAGis** suchen und den Eintrag **SAGis XPlanung** wählen
4. **Erweiterung installieren**

Ist SAGis XPlanung bereits aus einer Plugin-Datei installiert, muss die Erweiterung vorher nicht entfernt werden. Alle
Einstellungen, Konfigurationen und Daten bleiben erhalten.

Die Anleitung finden Sie auch auf der Seite des Repositorys:
[Anleitung zum NTI Plugin-Repository](https://qgisplugins.sagisweb.de/Instructions). Bei Problemen mit dem Zugang
wenden Sie sich an [support-de@nti-group.com](mailto:support-de@nti-group.com).


## Installation über Plugin-Datei
<div><span class="full-label">Vollversion</span></div>

Alternativ zum NTI Plugin-Repository kann die Vollversion auch aus einer von NTI bereitgestellten Plugin-Datei
installiert werden. Updates werden dann nicht automatisch angezeigt, sondern müssen ebenfalls als Plugin-Datei
installiert werden.

1. Erweiterungsmanager aufrufen: **Erweiterungen | Erweiterungen verwalten und installieren…**
2. Option **Aus ZIP installieren** in der Seitenleiste wählen
3. Dateipfad zum Archiv der Anwendung auswählen (SAGis.XPlanung_&lt;version&gt;.zip)
4. **Erweiterung installieren**
    <figure markdown="span">
     ![Plugin Installation File](../assets/plugin-manager-installation.png)
    </figure>
