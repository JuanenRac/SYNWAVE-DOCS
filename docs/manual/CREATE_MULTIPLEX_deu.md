<!-- =============================================================================
SYNWAVE - user documentation
Copyright (C) JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>
GPL-3.0-or-later - see LICENSE
Written by tools/make_manual.py - edit tools/manual_src, not this file.
============================================================================= -->

[English](CREATE_MULTIPLEX.md) | [Español](CREATE_MULTIPLEX_spa.md) | **Deutsch** | [Français](CREATE_MULTIPLEX_fra.md) | [Italiano](CREATE_MULTIPLEX_ita.md) | [日本語](CREATE_MULTIPLEX_jpn.md) | [简体中文](CREATE_MULTIPLEX_zho.md) | [Português](CREATE_MULTIPLEX_por.md)

# Erstelle deinen Multiplex

Diese Anleitung erstellt Schritt für Schritt einen DAB+-Multiplex aus Internetradiosendern, mit SYNWAVE-STUDIO (im Webbrowser) oder mit dem Bildschirm SYNWAVE-HMI.

**Es ist Software mit echtem Ton. Es gibt keinen Funkausgang: es wird nichts gesendet.** Das Ergebnis sind eine ETI-Datei und ein EDI-Strom. Erprobt wurde es auf einem Raspberry Pi CM5 mit zehn Sendern: Die ETI-Datei wuchs und begann bei 100 MB von vorn, und drei mit dem Software-Empfänger decodierte Sender hatten Ton. Mit einem DAB-Empfänger oder einem Sender wurde es nicht erprobt, und das Bearbeiten am Bildschirm nur in seinem Simulator.

Es ist ein einziger Multiplex, getrennt von den vier DAB-Ausgängen des Servers (Seite **Alle Ausgänge**), die simuliert sind.

## 1. Was du brauchst

| Teil | Version | Aufgabe |
|---|---|---|
| SYNWAVE-SERVER | 0.0.8 oder neuer | Benutzer und die Befehle von Studio und Bildschirm |
| SYNWAVE-STUDIO | 0.0.7 oder neuer | Der Editor im Browser |
| SYNWAVE-MUX | 0.0.7 oder neuer | Der Senderdienst: holt die Streams, codiert und multiplext sie |
| SYNWAVE-HMI (optional) | 0.0.6 oder neuer | Der Editor auf einem Touchbildschirm |
| SYNWAVE-TOOLS | 0.0.4 oder neuer | Der Stream-Inspektor und der Software-Empfänger (Befehl `synwave-tools`), vom selben Befehl installiert |

- Ein Raspberry Pi CM5 mit Debian trixie (arm64) und Internetzugang, mit `git`, `python3` und `openssl`.
- In diesem Versuch mit zehn Sendern belegte der Senderdienst etwa zwei der vier Kerne des CM5 und 1,5 GB Arbeitsspeicher. Mehr Sender brauchen mehr.
- Die Adressen der Streams (`http` oder `https`), die du verwenden darfst.

## 2. Installieren

Auf der Maschine installiert ein Befehl die neuesten veröffentlichten Versionen mit Server, Studio und Senderdienst:

```bash
d=$(mktemp -d) && git clone -q --depth 1 https://github.com/JuanenRac/SYNWAVE-OS.git "$d" && sudo python3 "$d/tools/update_cm5.py" --lan --apply
```

Er endet mit `CHECK=PASS` oder `CHECK=FAIL`. Lies danach das Token des ersten Administrators, öffne `https://<host>:8471`, melde dich damit an, lege unter **Sicherheit** deinen Benutzer mit der Rolle **Ingenieur** an und lösche die Tokendatei:

```bash
sudo cat /etc/synwave/first-admin-token
sudo rm /etc/synwave/first-admin-token
```

Das Zertifikat ist selbstsigniert, daher warnt der Browser, bis du ihm vertraust. `--lan` öffnet Studio für dein Netz; öffne es nie zum Internet.

Der Senderdienst startet mit **zehn Beispielsendern nur für Labortests**. Ton und Logos gehören den jeweiligen Sendern: gib sie nicht weiter und sende sie nicht.

## 3. Kapazität

Ein Multiplex hat 864 Kapazitätseinheiten (CU), und der Senderdienst nimmt höchstens 32 Sender an. Mit DAB+ und Fehlerschutz 3-A (Werkseinstellung):

| Bitrate (kbit/s) | CU je Sender | Sender dieser Rate, die passen |
|---|---|---|
| 32 | 24 | 32 |
| 48 | 36 | 24 |
| 64 | 48 | 18 |
| 80 | 60 | 14 |
| 96 (Werkseinstellung) | 72 | 12 |
| 128 | 96 | 9 |

Ein Multiplex, der nicht passt, wird abgelehnt.

## 4. Mit Studio

Öffne **Ausstrahlung** und, falls die zwei Reiter erscheinen, **Sender live**. Du brauchst die Rolle Ingenieur oder Administrator. Änderungen gelten sofort.

1. **Leer beginnen:** drücke **Neuer Multiplex**, dann **Leer beginnen** und bestätige. Willst du die Beispiele vorher behalten, gib einen Namen ein und drücke **Speichern als**.
2. **Benennen:** **Multiplexnamen ändern**: Name (bis 16 Zeichen, ohne Akzente), Kurzname (8), Kennung EId (4 Hexadezimalziffern) und Ländercode ECC (2). `E5F0` und `E2`, die mitgelieferten Werte, sind Laborkennungen Spaniens; ein echter Multiplex nutzt die ihm zugeteilten.
3. **Stream prüfen:** **Stream vor dem Hinzufügen prüfen** zeigt seinen Pegel, bevor er in den Multiplex kommt.
4. **Hinzufügen:** **+ Sender hinzufügen**. Nötig sind nur Name und Adresse des Streams; der Name am Empfänger, der Kurzname und die Dienstkennung entstehen aus dem Namen. Möglich sind auch eine Ersatzadresse, eine Ersatzdatei, der Text für Streams ohne Titel, Programmtyp, Sprache, DAB+ oder DAB (MPEG Layer II), Kanalmodus, Bitrate, Fehlerschutz und Logo. Drücke **Speichern**. Wiederhole das für jeden Sender.
5. **Kontrollieren:** jede Karte zeigt Pegelanzeigen, den Titel des Streams, die laufende Quelle und ihre Alarme. **Hier anhören** spielt ihn im Browser ab.
6. **Ordnen und anpassen:** die Pfeile ändern die Reihenfolge; **Unterkanäle** zeigt, was jeder Dienst belegt.
7. **Sichern:** öffne **Gespeicherte Multiplexe**, gib einen Namen ein und drücke **Speichern als**. Ein gespeicherter Multiplex ist eine Kopie: er ändert sich erst beim erneuten Speichern.
8. **Ausgänge:** **ETI- und EDI-Ausgänge** zeigt die Ziele und ergänzt weitere EDI-Ziele über UDP oder TCP (aus, bis du sie anlegst). **Ausgang anhalten** und **Ausgang starten** stoppen und starten den Multiplexer.

Änderungen an Namen, Reihenfolge oder Bitrate starten den Multiplexer neu und unterbrechen den Ausgang für einige Sekunden; Studio fragt vorher. Jede Funktion des Editors lässt sich unter **Funktionen** abschalten.

Ein Stream aus deinem eigenen Netz wird abgelehnt, bis du ihn erlaubst:

```bash
sudoedit /etc/synwave/stations.conf      # private_networks = 192.168.1.0/24
sudo systemctl restart synwave-stations
```

**Quellen und Codierung.** Jeder Sender nimmt einen `http`- oder `https`-Stream (MP3, AAC oder Ogg, eine `.pls`- oder `.m3u`-Liste oder HLS), danach die Ersatzadresse, danach die Ersatzdatei; klingt nichts, gibt es Stille und einen Alarm. Codiert wird als DAB+ (oder DAB, MPEG Layer II) mit ODR-AudioEnc und ODR-PadEnc, Programmen von Opendigitalradio aus dem Debian-Archiv, oder mit einem eigenen Befehl (`encoder = custom` in `/etc/synwave/stations.conf`). Die Lautheit wird auf etwa -23 LUFS angeglichen, je Sender abschaltbar. Der Titel des Streams geht als Dynamic Label hinaus und das Logo als Slide.

## 5. Ohne Empfänger prüfen

1. **In Studio oder am Bildschirm:** Jeder Sender zeigt seine Pegel, den Titel seines Streams und die laufende Quelle, ohne Alarm. Gemessen wird der Ton, der in den Codierer geht, nicht was aus dem Multiplex kommt.

2. **Der Strom:** Der Multiplexer schreibt `out.eti` und `out.edi` nach `/var/lib/synwave-stations/chain` (jede Datei beginnt bei 100 MB von vorn; zum Lesen braucht es `sudo`) und liefert ETI live auf `127.0.0.1:9101` und EDI auf `127.0.0.1:9100` (nur vom Rechner selbst). Der Inspektor listet das Ensemble, seine Dienste, die Unterkanäle und die Fehler:

```bash
systemctl status synwave-stations
sudo synwave-tools inspector /var/lib/synwave-stations/chain/out.eti
```

3. **Der Ton:** Der Software-Empfänger nimmt den Multiplexstrom, kein Signal aus der Luft, listet seine Dienste und decodiert einen davon. Zeichne 20 Sekunden EDI auf, liste die Dienste und schreibe einen in eine WAV-Datei. `<name>` ist der Name, den `--list` zeigt (der Name im Empfänger, bis zu 16 Zeichen). Der Schnitt am Anfang und Ende der Aufnahme kann als EDI-Fehler gemeldet werden.

```bash
sudo apt install netcat-openbsd      # once
timeout 20 nc 127.0.0.1 9100 > ~/synwave.edi
synwave-tools receiver ~/synwave.edi --list
synwave-tools receiver ~/synwave.edi --service "<name>" --wav ~/synwave.wav --meter
```

Um die Aufnahme oder den Multiplex live (Strg+C beendet) über den Tonausgang des Rechners zu hören:

```bash
aplay ~/synwave.wav
nc 127.0.0.1 9100 | synwave-tools receiver - --service "<name>" --pcm - | aplay -f S16_LE -r 48000 -c 2
```

4. **Im Webbrowser:** SYNWAVE-TOOLS hat auch einen Player. Er ist neuer als Version 0.0.4; solange keine Veröffentlichung ihn enthält, starte ihn aus einer Kopie des Repositorys. Nichts startet ihn von selbst. Er listet die Dienste und spielt einen ab, mit Text, Bild und Pegel; öffne `http://127.0.0.1:8081/` auf dem Rechner und beende ihn mit Strg+C. Er hört nur auf dem Rechner selbst: für einen anderen Computer ergänze `--web <Adresse>:8081` mit `--password-file <Datei>` (das Passwort ist keine Verschlüsselung, also nur in einem vertrauenswürdigen Netz).

```bash
git clone --depth 1 https://github.com/JuanenRac/SYNWAVE-TOOLS.git
sudo apt install libfaad2            # once, for DAB+ sound
PYTHONPATH=SYNWAVE-TOOLS/src python3 -m synwave_tools.player tcp://127.0.0.1:9100
```

Das zeigt, dass der Multiplex wohlgeformt ist und Ton trägt. Über den Modulator, einen Sender, die Versorgung oder das Verhalten eines echten DAB-Empfängers sagt es nichts.

## 6. Mit dem HMI-Bildschirm

Der Bildschirm kann dasselbe, außer ein Logo hochladen, eine Ersatzdatei setzen und abhören. Er wurde nicht auf einem echten Display erprobt.

**Vorher:**

- Schreibe die Firmware der neuesten Version (Datei `synwave-hmi-<version>-esp32p4-complete.bin`); das löscht das Display:

```bash
python -m esptool --chip esp32p4 -p <port> -b 460800 write-flash 0x0 synwave-hmi-<version>-esp32p4-complete.bin
```

- Der Bildschirm braucht ein Token mit der Rolle **engineer**, und die PIN-Anmeldung muss am Server aus sein (Werkseinstellung): eine PIN-Sitzung darf den Multiplex nur ansehen. Erzeuge das Token und ergänze es in der Liste `tokens`:

```bash
python3 -c 'import secrets,hashlib; t=secrets.token_urlsafe(32); print(t, hashlib.sha256(t.encode()).hexdigest())'
sudoedit /etc/synwave/security.json      # "tokens": {"actor": "screen", "role": "engineer", "token_sha256": "<SHA-256>"}
sudo systemctl restart synwave-server
```

**Am Bildschirm:**

1. **Update:** **Technikercode festlegen**.
2. **Netzwerk:** wähle die Datenquelle **Netzwerkserver**, gib die Serveradresse `https://<host>:8471` und das Zugriffstoken ein und drücke **Speichern**.
3. Drücke **Koppeln: Zertifikat lesen**, vergleiche den Fingerabdruck mit dem der Maschine und drücke **Stimmt: vertrauen**. So siehst du ihn auf der Maschine:

```bash
openssl x509 -in /etc/synwave/tls/server.crt -noout -fingerprint -sha256
```

4. **Sender**, Reiter **DAB+-Streaming**.
5. **Gespeichert** → **Leer beginnen**. **Name** benennt den Multiplex um.
6. **Sender hinzufügen:** Name und Adresse; **Stream prüfen**; dann **Speichern**. Codierung, Bitrate, Fehlerschutz, Sprache, Namen und Ersatzadresse stehen im selben Fenster.
7. Die Pfeile ändern die Reihenfolge; **Gespeichert** sichert den ganzen Multiplex; **Ausgang anhalten** und **Ausgang starten**.

Jeder Befehl verlangt eine Bestätigung und den Technikercode.

## 7. Wenn etwas nicht geht

| Anzeichen | Was prüfen |
|---|---|
| Studio zeigt keine Streaming-Sender | Der Dienst `synwave-stations` muss laufen (`journalctl -u synwave-stations`) |
| Ein Sender ist stumm | Seine Adresse, die Ersatzadresse und der Alarm auf der Karte; eine lokale Adresse braucht `private_networks` |
| Keine Schaltfläche zum Hinzufügen oder Ändern | Die Rolle muss Ingenieur oder Administrator sein |
| Der Bildschirm zeigt den Multiplex nur an | Token mit der Rolle engineer, PIN-Anmeldung aus, Technikercode gesetzt |
| Multiplex voll oder zu viele Einheiten | Eine Bitrate senken oder einen Sender entfernen |
| Alarm `CERTIFICATE` | Das Zertifikat der `https`-Adresse ist nicht gültig: Adresse berichtigen oder `tls_verify` nur für diesen Sender ausschalten, wenn du ihm vertraust |

## 8. Vor der Nutzung

- Verwende nur Streams, die du weiterverbreiten darfst.
- Der Betrieb eines Senders erfordert eine Lizenz; echte Kennungen teilt deine Behörde zu.
- Nichts davon wurde auf SYNWAVE-Hardware validiert.
