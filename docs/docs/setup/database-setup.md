---
hide:
  - path
---

# Einrichtung der Datenbank

SAGis XPlanung speichert alle Pläne in einer PostgreSQL-Datenbank mit der Erweiterung PostGIS. Die Einrichtung
erfolgt in zwei Schritten:

1. [PostgreSQL und PostGIS installieren](#postgresql-und-postgis-installieren) – entfällt, wenn bereits ein
   PostgreSQL-Server mit PostGIS zur Verfügung steht, z. B. in Ihrer IT
2. [Datenquelle in SAGis XPlanung einrichten](#datenquelle-in-sagis-xplanung-einrichten)

---

## PostgreSQL und PostGIS installieren { #postgresql-und-postgis-installieren }

Der PostgreSQL-Server kann auf demselben Rechner wie QGIS oder auf einem zentralen Server installiert werden. Arbeiten
mehrere Personen mit denselben Plänen, empfiehlt sich ein zentraler Server, auf den alle Arbeitsplätze zugreifen.

=== ":fontawesome-brands-windows: Windows"

    <div class="procedure" markdown="block">
    <h4>PostgreSQL installieren</h4>

    1. Installationsprogramm für Windows von der
       [PostgreSQL-Downloadseite](https://www.postgresql.org/download/windows/) herunterladen
       (Installer von EDB)
    2. Installationsprogramm ausführen und mindestens die Komponenten **PostgreSQL Server**, **pgAdmin 4** und
       **Stack Builder** auswählen
    3. Ein Passwort für den Datenbank-Administrator `postgres` festlegen

        !!! warning "Passwort aufbewahren"
            Dieses Passwort wird später beim Anlegen der XPlan-Datenbank benötigt.

    4. Den vorgeschlagenen Port `5432` übernehmen und die Installation abschließen
    </div>

    <div class="procedure" markdown="block">
    <h4>PostGIS installieren</h4>

    1. Am Ende der PostgreSQL-Installation die Option zum Start von **Stack Builder** aktiviert lassen (oder Stack
       Builder später über das Startmenü aufrufen)
    2. Den soeben installierten PostgreSQL-Server auswählen
    3. In der Kategorie **Spatial Extensions** das Paket **PostGIS 3.x Bundle** wählen und installieren
    4. Die Option zum Anlegen einer räumlichen Beispieldatenbank kann abgewählt werden; SAGis XPlanung legt seine
       Datenbank selbst an

    !!! warning "Umgebungsvariablen"
        Während der Installation von PostGIS wird gefragt, ob Umgebungsvariablen wie `GDAL_DATA` oder `PROJ_LIB`
        registriert werden sollen. Beantworten Sie diese Fragen mit **Nein**, wenn QGIS auf demselben Rechner
        installiert ist: Diese Variablen gelten systemweit und können dazu führen, dass QGIS Koordinatensysteme oder
        Datenformate nicht mehr korrekt verarbeitet.
    </div>

    <div class="procedure" markdown="block">
    <h4>Zugriff von anderen Rechnern erlauben (optional)</h4>

    Nur erforderlich, wenn QGIS auf anderen Rechnern als dem PostgreSQL-Server läuft.

    1. In der Datei `pg_hba.conf` im Datenverzeichnis (standardmäßig
       `C:\Program Files\PostgreSQL\<version>\data`) eine Zeile für das Netz der Arbeitsplätze ergänzen, z. B.:

        ```text
        host    all    all    192.168.1.0/24    scram-sha-256
        ```

    2. Prüfen, ob in der Datei `postgresql.conf` im selben Verzeichnis `listen_addresses = '*'` gesetzt ist
    3. Den Dienst **postgresql-x64-&lt;version&gt;** über die Windows-Dienste (`services.msc`) neu starten
    4. Den Port `5432` in der Windows-Firewall für eingehende Verbindungen freigeben
    </div>

=== ":fontawesome-brands-linux: Linux (Debian/Ubuntu)"

    <div class="procedure" markdown="block">
    <h4>PostgreSQL und PostGIS installieren</h4>

    Aktuelle Versionen von PostgreSQL und PostGIS stellt das Paket-Repository des PostgreSQL-Projekts bereit
    ([Anleitung](https://www.postgresql.org/download/linux/)):

    1. Paket-Repository des PostgreSQL-Projekts einrichten:

        ```bash
        sudo apt install -y postgresql-common
        sudo /usr/share/postgresql-common/pgdg/apt.postgresql.org.sh
        ```

    2. PostgreSQL und PostGIS installieren (Versionsnummer bei Bedarf anpassen):

        ```bash
        sudo apt install -y postgresql-17 postgresql-17-postgis-3
        ```

    3. Ein Passwort für den Datenbank-Administrator `postgres` festlegen:

        ```bash
        sudo -u postgres psql -c "\password postgres"
        ```

        !!! warning "Passwort aufbewahren"
            Dieses Passwort wird später beim Anlegen der XPlan-Datenbank benötigt.
    </div>

    <div class="procedure" markdown="block">
    <h4>Zugriff von anderen Rechnern erlauben (optional)</h4>

    Nur erforderlich, wenn QGIS auf anderen Rechnern als dem PostgreSQL-Server läuft.

    1. In der Datei `/etc/postgresql/<version>/main/postgresql.conf` den Eintrag `listen_addresses` setzen:

        ```text
        listen_addresses = '*'
        ```

    2. In der Datei `/etc/postgresql/<version>/main/pg_hba.conf` eine Zeile für das Netz der Arbeitsplätze ergänzen,
       z. B.:

        ```text
        host    all    all    192.168.1.0/24    scram-sha-256
        ```

    3. PostgreSQL neu starten:

        ```bash
        sudo systemctl restart postgresql
        ```

    4. Den Port `5432` in der Firewall freigeben, z. B. mit `ufw`:

        ```bash
        sudo ufw allow 5432/tcp
        ```
    </div>

### Eigener Datenbankbenutzer (empfohlen)

Für die tägliche Arbeit empfiehlt es sich, nicht den Administrator `postgres` zu verwenden, sondern einen eigenen
Datenbankbenutzer. Die folgenden SQL-Befehle werden einmalig als `postgres` ausgeführt, z. B. im Query Tool von
pgAdmin oder mit `psql`:

```sql
-- Benutzer anlegen, der eigene Datenbanken erstellen darf
CREATE ROLE xplanung LOGIN PASSWORD '<passwort>' CREATEDB;
```

Die Erweiterung PostGIS kann nur ein Administrator in einer Datenbank aktivieren. Damit der neue Benutzer die
XPlan-Datenbank trotzdem selbst anlegen kann, wird PostGIS in der Vorlagedatenbank `template1` aktiviert. Jede neu
angelegte Datenbank übernimmt die Erweiterung dann automatisch:

```sql
-- mit der Datenbank template1 verbunden ausführen
CREATE EXTENSION IF NOT EXISTS postgis;
```

Anschließend kann die XPlan-Datenbank im nächsten Schritt mit dem Benutzer `xplanung` angelegt werden.

---

## Datenquelle in SAGis XPlanung einrichten { #datenquelle-in-sagis-xplanung-einrichten }

=== "Neue Standard Datenquelle"

    !!! tip "Neu in Version 2.0.1"

    1. Einstellungen aufrufen: <b>SAGis | SAGis XPlanung | Einstellungen</b>
    2. Seite <b>Datenbank</b> aufrufen
    3. Option <b>Neue Datenbank anlegen</b> wählen
    4. Verbindungsinformation eintragen:
        <table>
            <tr>
                <th>Name</th>
                <td>
                    Beliebiger Name der zu erstellenden Datenbank
                    <div class="admonition warning">
                        <p class="admonition-title">Benennung der Datenbank</p>
                        <p> 
                            PostgreSQL erlaubt Namen, die mit kleinem Buchstaben (a-z) oder einem Unterstrich (_)
                            beginnen. Die nachfolgenden Zeichen dürfen Buchstaben, Ziffern (0-9) oder Unterstriche 
                            enthalten.
                        </p>
                    </div>
                </td>
            </tr>
            <tr>
                <th>Host</th>
                <td>Host-Adresse des PostgreSQL Server (<code>localhost</code>, wenn der Server auf demselben Rechner läuft)</td>
            </tr>
            <tr>
                <th>Port</th>
                <td>Der TCP Port des PostgreSQL Server (standardmäßig <code>5432</code>)</td>
            </tr>
            <tr>
                <th>Nutzername</th>
                <td>
                    Name eines PostgreSQL Nutzers mit Berechtigung zum Erstellen neuer Datenbanken und Tabellen, z. B.
                    <code>postgres</code> oder ein <a href="#eigener-datenbankbenutzer-empfohlen">eigener
                    Datenbankbenutzer</a>
                </td>
            </tr>
            <tr>
                <th>Passwort</th>
                <td>
                    Passwort zur Authentifizierung im Zusammenhang mit dem gewählten Nutzernamen
                    <div class="admonition warning">
                        <p class="admonition-title">Passwort der Datenbank</p>
                        <p> 
                            Das hier anzugebende Passwort ist kein neu zu wählendes Passwort, sondern das Passwort, 
                            welches bei Installation der Datenbank gewählt wurde (Admin-Passwort) oder ein Ihrem User 
                            zugewiesenes Passwort.
                        </p>
                    </div>
                </td>
            </tr>
        </table>
        <figure markdown="span">
            ![Auto Setup Datenbank](../assets/auto-database-setup.png)
        </figure>
    5. Mit Button <b>Erstellen</b> die neue Datenbank erstellen
    6. Nach erfolgreichem Erstellen der Datenbank mit Button <b>Konfiguration anwenden</b> die neue Datenbank als aktuelle Datenquelle festlegen


=== "Manuelle Konfiguration"

    <div class="procedure" markdown="1">
    <h4>Neue XPlan Datenbank anlegen</h4>

    !!! info

        Falls bereits eine XPlan-Datenbank besteht, kann dieser Schritt übersprungen werden

    1. Im PostgreSQL eine neue Datenbank anlegen, beispielsweise mit pgAdmin
    2. SQL-Skript (<b>create_&lt;version&gt;.sql</b>) zum Erzeugen des XPlan-Schemas in der Datenbank ausführen
    </div>

    <div class="procedure" markdown="block">
    <h4>Neue PostgreSQL Verbindung anlegen</h4>

    1. Im QGIS Bedienfeld **Browser** das Kontextmenü auf dem Menüpunkt **PostgreSQL** öffnen (rechte Maustaste)
    2. **Neue Verbindung** aufrufen
    3. Verbindungsinformationen der im Schritt zuvor angelegten Datenbank eintragen:
        <figure markdown="span">
            ![Manuelles Setup Datenbank](../assets/qgis-manual-db-setup.png)
        </figure>
    </div>

    <div class="procedure" markdown="block">
    <h4>Neue Datenquelle anlegen (SAGis XPlanung)</h4>

    1. Einstellungen aufrufen: **SAGis | SAGis XPlanung | Einstellungen**
    2. Seite **Datenbank** aufrufen
    3. Option **Verbindung** wählen
    4. In der Auswahlliste PostGIS Verbindung die neu angelegte Verbindung wählen
    5. Die Felder Nutzername und Passwort füllen, falls diese Information nicht in den QGIS-Optionen gesetzt wurde
    </div>
