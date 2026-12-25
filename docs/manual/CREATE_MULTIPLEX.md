<!-- =============================================================================
SYNWAVE - user documentation
Copyright (C) JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>
GPL-3.0-or-later - see LICENSE
Written by tools/make_manual.py - edit tools/manual_src, not this file.
============================================================================= -->

**English** | [Español](CREATE_MULTIPLEX_spa.md) | [Deutsch](CREATE_MULTIPLEX_deu.md) | [Français](CREATE_MULTIPLEX_fra.md) | [Italiano](CREATE_MULTIPLEX_ita.md) | [日本語](CREATE_MULTIPLEX_jpn.md) | [简体中文](CREATE_MULTIPLEX_zho.md) | [Português](CREATE_MULTIPLEX_por.md)

# Create your multiplex

This guide makes a DAB+ multiplex of internet radio stations with SYNWAVE, step by step, from SYNWAVE-STUDIO (a web browser) or from the SYNWAVE-HMI screen.

**It is software with real audio. There is no radio output: nothing is transmitted.** The result is an ETI file and an EDI stream. It has been tried on a Raspberry Pi CM5 with ten stations: the ETI file grew and was started again at 100 MB, and three stations decoded with the software receiver had sound. It has not been tried with a DAB receiver or with a transmitter, and editing from the screen has only been tried in its simulator.

This is one multiplex, apart from the four DAB outputs of the server (**All outputs** page), which are simulated.

## 1. What you need

| Part | Version | What it does |
|---|---|---|
| SYNWAVE-SERVER | 0.0.8 or newer | Users and the orders of Studio and the screen |
| SYNWAVE-STUDIO | 0.0.7 or newer | The editor in the browser |
| SYNWAVE-MUX | 0.0.7 or newer | The station service: takes the streams, encodes and multiplexes them |
| SYNWAVE-HMI (optional) | 0.0.6 or newer | The editor on a touch screen |
| SYNWAVE-TOOLS | 0.0.4 or newer | The stream inspector and the software receiver (command `synwave-tools`), installed by the same command |

- A Raspberry Pi CM5 with Debian trixie (arm64) and Internet access, plus `git`, `python3` and `openssl`.
- In that test with ten stations the station service used about two of the four cores of the CM5 and 1.5 GB of memory. More stations need more.
- The addresses of the streams (`http` or `https`) that you are allowed to use.

## 2. Install

On the machine, one command installs the latest published releases, with the server, Studio and the station service:

```bash
d=$(mktemp -d) && git clone -q --depth 1 https://github.com/JuanenRac/SYNWAVE-OS.git "$d" && sudo python3 "$d/tools/update_cm5.py" --lan --apply
```

It ends with `CHECK=PASS` or `CHECK=FAIL`. Then read the token of the first administrator, open `https://<host>:8471`, sign in with it, create your user with the **Engineer** role in **Security**, and delete the token file:

```bash
sudo cat /etc/synwave/first-admin-token
sudo rm /etc/synwave/first-admin-token
```

The certificate is self-signed, so the browser warns until you trust it. `--lan` opens Studio to your network; never open it to the Internet.

The station service starts with **ten example stations for laboratory tests only**. Their audio and logos belong to their broadcasters: do not pass them on and do not transmit them.

## 3. Capacity

A multiplex has 864 capacity units (CU) and the station service takes at most 32 stations. With DAB+ and protection 3-A (the factory value):

| Bit rate (kbit/s) | CU per station | Stations of this rate that fit |
|---|---|---|
| 32 | 24 | 32 |
| 48 | 36 | 24 |
| 64 | 48 | 18 |
| 80 | 60 | 14 |
| 96 (as shipped) | 72 | 12 |
| 128 | 96 | 9 |

A multiplex that does not fit is refused.

## 4. With Studio

Open **Broadcast** and, if the two tabs are shown, **Live stations**. You need the Engineer or Administrator role. Changes are applied at once.

1. **Start empty:** press **New multiplex**, then **Start empty**, and confirm. To keep the examples first, write a name and press **Save as**.
2. **Name it:** **Edit multiplex name**: name (up to 16 characters, no accents), short name (8), identifier EId (4 hexadecimal digits) and country code ECC (2). `E5F0` and `E2`, the values that come with it, are laboratory identifiers of Spain; a real multiplex uses the ones it has been given.
3. **Try a stream:** **Test a stream before adding it** shows its level before it enters the multiplex.
4. **Add it:** **+ Add station**. Only the name and the stream address are needed; label, short label and service identifier are made from the name. You can also set a backup address, a fallback file, the text shown when the stream sends no title, programme type, language, DAB+ or DAB (MPEG Layer II), channel mode, bit rate, protection and logo. Press **Save**. Repeat for each station.
5. **Check it:** every card shows its level meters, the stream title, the source on air and its alarms. **Listen here** plays it in the browser.
6. **Order and adjust:** the arrows change the order; **Sub-channels** shows what each service takes.
7. **Keep it:** open **Saved multiplexes**, write a name and press **Save as**. A saved multiplex is a copy: it changes only when you save it again.
8. **Outputs:** **ETI and EDI outputs** shows where they go and adds further EDI destinations over UDP or TCP (off until you add them). **Stop output** and **Start output** stop and start the multiplexer.

Changes to names, order or bit rate restart the multiplexer and cut the output for a few seconds; Studio asks first. Every function of the editor can be switched off in **Functions**.

A stream of your own network is refused until you allow it:

```bash
sudoedit /etc/synwave/stations.conf      # private_networks = 192.168.1.0/24
sudo systemctl restart synwave-stations
```

**Sources and coding.** Each station takes an `http` or `https` stream (MP3, AAC or Ogg, a `.pls` or `.m3u` playlist, or HLS), then the backup address, then the fallback file; when none sounds there is silence and an alarm. It is encoded as DAB+ (or DAB, MPEG Layer II) with ODR-AudioEnc and ODR-PadEnc, programs of Opendigitalradio installed from the Debian archive, or with a command of your own (`encoder = custom` in `/etc/synwave/stations.conf`). The loudness is evened towards -23 LUFS, with a switch for each station. The title of the stream goes out as dynamic label and the logo as a slide.

## 5. Check it without a receiver

1. **In Studio or on the screen:** every station shows its levels, the title of its stream and the source that is playing, with no alarm. This measures the audio that goes into the encoder, not what comes out of the multiplex.

2. **The stream:** the multiplexer writes `out.eti` and `out.edi` in `/var/lib/synwave-stations/chain` (each is started again at 100 MB; reading them needs `sudo`) and serves live ETI on `127.0.0.1:9101` and EDI on `127.0.0.1:9100` (from the machine only). The inspector lists the ensemble, its services, the sub-channels and the errors:

```bash
systemctl status synwave-stations
sudo synwave-tools inspector /var/lib/synwave-stations/chain/out.eti
```

3. **The sound:** the software receiver takes the multiplex stream, not a signal from the air, lists its services and decodes one. Record 20 seconds of EDI, list the services and write one of them to a WAV file. `<name>` is the one `--list` shows (the name on the receiver, up to 16 characters). The cut at the start and the end of the recording may be reported as an EDI error.

```bash
sudo apt install netcat-openbsd      # once
timeout 20 nc 127.0.0.1 9100 > ~/synwave.edi
synwave-tools receiver ~/synwave.edi --list
synwave-tools receiver ~/synwave.edi --service "<name>" --wav ~/synwave.wav --meter
```

To hear the recording, or the multiplex live (Ctrl+C stops it), on the audio output of the machine:

```bash
aplay ~/synwave.wav
nc 127.0.0.1 9100 | synwave-tools receiver - --service "<name>" --pcm - | aplay -f S16_LE -r 48000 -c 2
```

4. **In a web browser:** SYNWAVE-TOOLS also has a player. It is newer than release 0.0.4, so until a release has it, run it from a copy of the repository. Nothing starts it by itself. It lists the services and plays one, with its label, picture and level; open `http://127.0.0.1:8081/` on the machine and stop it with Ctrl+C. It listens on the machine only: to use it from another computer add `--web <address>:8081` with `--password-file <file>` (the password is not encryption, so only on a network you trust).

```bash
git clone --depth 1 https://github.com/JuanenRac/SYNWAVE-TOOLS.git
sudo apt install libfaad2            # once, for DAB+ sound
PYTHONPATH=SYNWAVE-TOOLS/src python3 -m synwave_tools.player tcp://127.0.0.1:9100
```

This shows that the multiplex is well formed and carries sound. It says nothing about the modulator, a transmitter, coverage or how a real DAB receiver behaves.

## 6. With the HMI screen

The screen can do the same, except uploading a logo, setting a fallback file and listening. Nothing of it has been tried on a real display.

**Before:**

- Write the firmware of the latest release (file `synwave-hmi-<version>-esp32p4-complete.bin`); this erases the display:

```bash
python -m esptool --chip esp32p4 -p <port> -b 460800 write-flash 0x0 synwave-hmi-<version>-esp32p4-complete.bin
```

- The screen needs a token with the **engineer** role, and PIN sign-in must be off on the server (as shipped): a PIN session can only watch the multiplex. Make the token and add it to the list `tokens`:

```bash
python3 -c 'import secrets,hashlib; t=secrets.token_urlsafe(32); print(t, hashlib.sha256(t.encode()).hexdigest())'
sudoedit /etc/synwave/security.json      # "tokens": {"actor": "screen", "role": "engineer", "token_sha256": "<SHA-256>"}
sudo systemctl restart synwave-server
```

**On the screen:**

1. **Update:** **Set technician code**.
2. **Network:** choose the data source **Network server**, write the server address `https://<host>:8471` and the access token, and press **Save**.
3. Press **Pair: read the certificate**, compare the fingerprint with the one of the machine and press **It matches: trust it**. To see it on the machine:

```bash
openssl x509 -in /etc/synwave/tls/server.crt -noout -fingerprint -sha256
```

4. **Stations**, tab **DAB+ streaming**.
5. **Saved** → **Start empty**. **Name** renames the multiplex.
6. **Add station:** name and address; **Check the stream**; then **Save**. Coding, bit rate, protection, language, labels and backup address are in the same window.
7. The arrows change the order; **Saved** keeps the whole multiplex; **Stop output** and **Start output**.

Every order asks for confirmation and for the technician code.

## 7. If something fails

| Symptom | What to check |
|---|---|
| Studio shows no streaming stations | The service `synwave-stations` must be running (`journalctl -u synwave-stations`) |
| A station is silent | Its address, the backup address and the alarm on its card; a local address needs `private_networks` |
| No button to add or change | The role must be Engineer or Administrator |
| The screen only shows the multiplex | Token with the engineer role, PIN sign-in off, technician code set |
| "Multiplex full" or too many units | Lower a bit rate or remove a station |
| Alarm `CERTIFICATE` | The certificate of the `https` address is not good: fix the address, or turn `tls_verify` off for that station only if you trust it |

## 8. Before using it

- Use only streams you have permission to retransmit.
- Operating a transmitter requires a licence, and real identifiers are assigned by your authority.
- Nothing here has been validated on SYNWAVE hardware.
