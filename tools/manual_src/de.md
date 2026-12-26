# SYNWAVE Benutzer- und Installationshandbuch

**Nichts von SYNWAVE ist auf Hardware validiert.** Der Server arbeitet mit einem simulierten Teilsystem, nichts sendet, und keine hier beschriebene Aktion startet eine Aussendung. Dieses Handbuch beschreibt die neuesten veröffentlichten Versionen. Schritt für Schritt zu einem Multiplex aus Internetradios: [Erstelle deinen Multiplex]{guide}.

## 1. Die Teile

| Teil | Repository | Wofür |
|---|---|---|
| Server | SYNWAVE-SERVER | Zustand, Benutzer, Alarme, Programmplan, RDS, Aktualisierungen; HTTP, WebSocket und MQTT |
| Studio | SYNWAVE-STUDIO | Bedienung und Konfiguration im Webbrowser |
| Android-App | SYNWAVE-ANDROID | Überwachung und Steuerung per Telefon oder Tablet |
| Uhren-App | SYNWAVE-WATCH-ANDROID | Status, Alarme und Hinweise auf einer Wear-OS-Uhr |
| Wandbildschirm | SYNWAVE-HMI | Firmware des lokalen Bedienfelds für ein ESP32-P4-Touchdisplay |
| Installationsprogramm | SYNWAVE-OS | Installiert Server und Studio auf einem Compute Module |
| Betrieb | SYNWAVE-INFRA | Paketsignierung, Zustandsprüfung, Sicherung |
| Quellcode-Aktualisierer | SYNWAVE-UPDATER | Holt und aktualisiert die Repositorys auf einem Arbeitsrechner |

## 2. Voraussetzungen

- Zum Ausprobieren auf einem Rechner: Git und Node.js 22.13 oder neuer.
- Zur Installation: ein Raspberry Pi CM5 mit Debian trixie (arm64), Netzwerkzugang während der Installation sowie Python 3 und OpenSSL.
- Android-App: Android 8.0 oder neuer. Uhren-App: Wear OS 3 (Android 11) oder neuer. Zum Bauen braucht man das Android SDK und ein JDK.
- Quellcode-Aktualisierer: Python 3.10 oder neuer.

## 3. Auf einem Rechner ausprobieren

Erzeuge ein Token und seinen Hashwert. Gespeichert wird nur der Hashwert; bewahre das Token auf.

@@dev_token@@

Schreibe außerhalb des Repositorys eine Sicherheitsdatei mit diesem Hashwert:

@@dev_security@@

Starte den Server (er hört auf `http://127.0.0.1:8470`):

@@dev_server@@

Starte in einem zweiten Terminal das Studio und öffne `http://127.0.0.1:5179`:

@@dev_studio@@

## 4. Installation auf einem Compute Module

Das Installationsprogramm wurde in einem Container erprobt, **nicht auf einem echten Gerät**. Eine Installation gibt niemals HF frei.

Ein Befehl installiert die neuesten veröffentlichten Versionen samt DAB+-Senderdienst:

@@mux_install@@

Von Hand:

**Schritt 1.** Auf dem Gerät, als dein Benutzer:

@@os_fetch@@

**Schritt 2.** Lege die sechs Dateien der Server- und Studio-Versionen in den Ordner `~/packages`: `synwave-server-X.Y.Z.tgz` und `synwave-studio-X.Y.Z.tgz`, jeweils mit `.sha256` und `.sig`. Unsignierte Pakete werden abgelehnt. Der öffentliche Schlüssel der Signatur der veröffentlichten Versionen ist `9f82f117a95f161e0aed3801250b510f038ca524f43d83624fc1273050c54bf0`; [wie man einen Download prüft](https://github.com/JuanenRac/SYNWAVE-SERVER/blob/main/docs/VERIFYING_DOWNLOADS.md). Eigene Pakete signierst du mit deinem eigenen Schlüssel und `tools/sign_package.mjs` aus SYNWAVE-SERVER.

**Schritt 3.** Prüfen, den Plan lesen (zweiter Befehl, er ändert nichts), dann installieren. `<host>` ist der Name oder die Adresse, die der Browser verwendet. Lass `--https-bind 0.0.0.0` weg, wenn das Studio nur auf dem Gerät selbst erreichbar sein soll.

@@os_install@@

Programme liegen in `/opt/synwave`, Einstellungen in `/etc/synwave`, Daten in `/var/lib/synwave/data`. Der Server bleibt auf `127.0.0.1:8470`; das Studio wird per HTTPS auf Port `8471` mit selbstsigniertem Zertifikat ausgeliefert, der Browser warnt also, bis du ihm vertraust (oder du gibst ein eigenes mit `--tls-cert` und `--tls-key` an). Die Firewall wird nicht angefasst: Öffne Port 8471 selbst, falls du eine hast.

**Schritt 4.** Öffne `https://<host>:8471`, melde dich mit dem Token des ersten Administrators an, lege deine Benutzer an und lösche die Token-Datei:

@@os_token@@

Telefon und Uhr können das Zertifikat an seinem Fingerabdruck prüfen:

@@fingerprint@@

## 5. Benutzer und Anmeldung

Es gibt keinen vorgegebenen Benutzer und kein vorgegebenes Passwort. Ein Administrator legt Benutzer im Bereich **Sicherheit** des Studios an (der Server braucht einen Datenordner, den das Installationsprogramm einrichtet).

| Rolle | Lesen | Quittieren | Konfigurieren | HF-Stummschaltung | Fehler löschen | Programm ändern | Aktualisieren |
|---|---|---|---|---|---|---|---|
| viewer | ja | nein | nein | nein | nein | nein | nein |
| operator | ja | ja | nein | ja | nein | ja | nein |
| engineer | ja | ja | ja | ja | nein | ja | nein |
| service | ja | ja | nein | ja | ja | nein | ja |
| administrator | ja | ja | nein | ja | ja | nein | ja |
| auditor | nein | nein | nein | nein | nein | nein | nein |

Die Rolle `auditor` liest nur das Audit. Passwörter haben mindestens 10 Zeichen. Jeder Benutzer kann im Bereich Sicherheit die Zwei-Schritt-Überprüfung (Code einer Authenticator-App) einschalten und erhält zehn einmal verwendbare Wiederherstellungscodes, die nur einmal angezeigt werden. Bewahre sie getrennt vom Telefon mit der App auf. Ein Administrator kann die Zwei-Schritt-Überprüfung eines anderen Benutzers zurücksetzen.

## 6. Studio verwenden

- **Kopfzeile:** Verbindung, Senderzustand, HF-Zustand, Benutzer, kritische Alarme und **HF-Stummschaltung anfordern**.
- **Übersicht:** Senderstatus, Zeitreferenz, Zustand der Teilsysteme, aktive Alarme, Telemetrie.
- **Alle Ausgänge:** bis zu 8 UKW-Sender und 4 DAB-Multiplexe gleichzeitig, jeder nach Bestätigung ein- oder ausschaltbar. Alles ist simuliert.
- **Ausstrahlung:** der Multiplex aus Internetradios ([Anleitung]{guide}) und die Multiplexdatei der simulierten DAB-Kette.
- **UKW**, **DAB**, **Endstufe** und Stromversorgung: Messwerte, als simuliert gekennzeichnet; Ausgangspegel nach Tageszeit (simulierter Ausgang).
- **HF:** Scharfschalten und Senden, nur an einen simulierten Supervisor und nur, wenn der Server es einschaltet. **Analysator:** was der HF-Analysator empfangen hat, mit relativen Pegeln.
- **Programm**, **RDS**, **Einstellungen**, Knoten, **Alarme**, Wartung, **Sicherheit** und **Hilfe**. An einen RDS-Codierer wird noch nichts gesendet.
- Profile sind nicht umgesetzt; die Bereiche für Validierung, Synchronisation und Netz sind noch leer. Design und Sprache wählt man in der Kopfzeile.

**HF-Stummschaltung anfordern** schaltet nur stumm. Die HF gilt erst als stumm, wenn die Bestätigung eingetroffen ist; jede andere Antwort bedeutet, dass die HF möglicherweise nicht stumm ist. Ausbleibende Messwerte erscheinen als veraltet oder unbekannt, nie als gut.

"In diesem Browser merken" hält die Anmeldung bis zum Abmelden; nicht auf gemeinsam genutzten Rechnern verwenden.

## 7. Android-App

Lade `SYNWAVE-ANDROID-<version>.apk` und die `.sha256` aus den Veröffentlichungen von SYNWAVE-ANDROID und installiere sie, oder baue eine Testversion und installiere sie mit eingeschaltetem USB-Debugging:

@@android_build@@

1. Öffne die App und gib die Serveradresse mit Port ein, zum Beispiel `<host>:8471`. Es gibt zwei Felder: Gerätenetz (Ethernet) und WLAN des Bildschirms.
2. Bei selbstsigniertem Zertifikat gib dessen SHA-256-Fingerabdruck ein.
3. Melde dich mit Benutzer und Passwort (und Einmalcode) an, oder gib ein Token ein, das nur liest.

Seiten: **Status** (mit Anforderung der HF-Stummschaltung), **Programm**, **Alarme**, **Einstellungen** und **System** (Aktualisierungen und Sicherung für berechtigte Rollen). Jeder Befehl wird bestätigt, keiner wird für später aufbewahrt. "Angemeldet bleiben" ist standardmäßig aus. Unverschlüsseltes `http://` wird nur zu einer privaten Netzadresse akzeptiert. Die App kann auf Wunsch neue Fehler- und kritische Alarme melden, nur solange sie geöffnet ist. Außerdem gibt es **Alle Ausgänge** (8 UKW und 4 DAB), das Spektrum, die Seite der DAB+-Sender, den Verlauf und die Seite zum Scharfschalten und Senden (simuliert).

## 8. Uhren-App

Lade `SYNWAVE-WATCH-ANDROID-<version>.apk` aus den Veröffentlichungen, oder baue sie:

@@watch_build@@

Die Uhr meldet sich mit Benutzer und Passwort oder mit einem Token an, oder sie übernimmt die Sitzung des Telefons: in der Telefon-App **Diese Sitzung an die Uhr senden**. Dafür muss auf dem Telefon der Fingerabdruck gespeichert sein, und beide Apps müssen mit demselben Schlüssel signiert sein (die veröffentlichten sind es). Vor der Anmeldung zeigt sie den Fingerabdruck: Vergleiche ihn mit dem des Servers.

Sie zeigt Senderzustand, Stummschaltungsanforderung und aktive Alarme, kann Alarme quittieren, wenn die Rolle es erlaubt, und hat eine Taste **STOPP** mit Rückfrage. Sie kann nicht scharfschalten, nicht senden und weder Konfiguration noch Fehler ändern. Hinweise bei geschlossener App sind optional und prüfen etwa alle 15 Minuten. **Kein Sicherheitsalarm.**

## 9. Wandbildschirm

Auf Hardware wurde nur dies erprobt: Die über USB auf ein Display geschriebene Firmware wird angezeigt, und das Display reagiert. Seiten, Touch, Netzwerk, USB-Verbindung und Updates wurden **auf keinem Display geprüft**. Sie ist für das Guition JC1060P470C (ESP32-P4) gebaut. Lade `synwave-hmi-<version>-esp32p4-complete.bin` aus den Veröffentlichungen von SYNWAVE-HMI und schreibe sie (dabei wird das Display gelöscht):

@@hmi_flash@@

Wähle am Display die Sprache unter **Einstellungen** und unter **Netzwerk** die Datenquelle: USB-Verbindung (Standard, nur Zustand und Stummschaltung) oder Netzwerkserver mit Adresse, dem Token eines `operator` (`engineer`, um technische Einstellungen und den Multiplex zu ändern) und der Kopplung seines Zertifikats per Fingerabdruck. Lege bei der Installation auf der Seite **Update** den Technikercode fest. Auf der Rechnerseite bedient `synwave-hmi-link` von SYNWAVE-HMI oder `hmi-bridge` von SYNWAVE-SERVER die USB-Verbindung (ab Werk aus, siehe dort `docs/HMI_USB.md`); nutze eines von beiden, nie beide.

## 10. Aktualisierungen

Jedes Paket braucht eine gültige Signatur. Alle automatischen Wege sind aus, bis du sie einschaltest, und nichts wird ohne Auftrag einer Person installiert.

### Aus dem Studio oder der Android-App

Schalte die Aktualisierungen einmal auf dem Gerät ein:

@@update_env@@

Dann als `service` oder `administrator` unter **Wartung**: die neueste Version von GitHub holen oder ein Paket mit Signatur hochladen, die Anzeige prüfen und sofort installieren (im Studio auch zu einer festen Zeit). Jede Installation wird zweimal bestätigt, verlangt einen bestätigt stummen und entschärften Sender und lässt ihn stumm. Antwortet die neue Version nicht, wird die vorherige wiederhergestellt. Man kann auch selbst zur vorherigen Version zurück.

### Über die Befehlszeile

Lege die neueren signierten Pakete in `~/packages` und führe den Installationsbefehl aus Abschnitt 4 erneut aus (`--node-archive` nur, um Node.js zu wechseln). Zurück:

@@os_rollback@@

### Wandbildschirm

Auf der Aktualisierungsseite: von GitHub, oder "Receive a package" und mit `tools/send_package.py` aus SYNWAVE-HMI senden. Der Technikercode ist nötig. Ein Abbild, das nicht stabil läuft, wird beim nächsten Neustart zurückgenommen.

### Android und Uhr

Die Apps aktualisieren sich nicht selbst: neue APK laden und über die alte installieren.

### Quellcode auf einem Arbeitsrechner

SYNWAVE-UPDATER klont, baut und aktualisiert jeweils ein Repository. Ohne deine Auswahl wird nichts aktualisiert.

@@updater@@

## 11. Sicherung, Prüfung und Deinstallation

Die Gerätesicherung ist **nicht verschlüsselt** und enthält Schlüssel: Bewahre sie so sorgfältig auf wie das Gerät.

@@backup@@

Wiederherstellen:

@@restore@@

Der Server bietet außerdem unter **Wartung** eine eigene verschlüsselte Sicherung (Passphrase mit mindestens 12 Zeichen). Ihre Wiederherstellung verlangt einen stummen und entschärften Sender und beendet alle Sitzungen.

Zustandsprüfung (ändert nichts):

@@doctor@@

Programme entfernen; Einstellungen und Daten bleiben, außer mit `--purge`:

@@uninstall@@

## 12. Sicherheit

- Ein von Software angezeigter stummer oder entschärfter Zustand ist keine Sicherheitseinrichtung. Das letzte Wort hat die unabhängige Hardware-Sperre.
- Ein fehlender oder alter Wert bedeutet unbekannt.
- Schließe nicht im Vertrauen auf diese Software eine Antenne, einen Verstärker oder eine HF-Last an: nichts davon ist auf Hardware validiert.
- Der Betrieb eines Senders erfordert in deinem Land eine Genehmigung.

## 13. Wenn etwas nicht geht

| Symptom | Prüfen |
|---|---|
| Anmeldung nicht möglich | Token-Hashwert oder Benutzer; nach 10 Fehlversuchen in einer Minute eine Minute warten |
| Studio erhält keine Live-Ereignisse | `SYNWAVE_ALLOWED_ORIGINS` muss die Adresse des Studios enthalten |
| Der Server startet nicht | Eine Einstellung mit unverständlichem Wert; `sudo journalctl -u synwave-server` lesen |
| Pakete werden abgelehnt | `.sha256` oder `.sig` fehlt, oder anderer öffentlicher Schlüssel |
| Die App verbindet nicht | Port 8471 offen, Adresse mit Port, richtiger Fingerabdruck |
| Aktualisierung abgelehnt | Grund lesen: abgeschaltet, kein öffentlicher Schlüssel, falsche Signatur oder Sender nicht ruhig |
