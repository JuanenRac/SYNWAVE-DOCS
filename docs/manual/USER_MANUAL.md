<!-- =============================================================================
SYNWAVE - user documentation
Copyright (C) JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>
GPL-3.0-or-later - see LICENSE
Written by tools/make_manual.py - edit tools/manual_src, not this file.
============================================================================= -->

**English** | [Español](USER_MANUAL_spa.md) | [Deutsch](USER_MANUAL_deu.md) | [Français](USER_MANUAL_fra.md) | [Italiano](USER_MANUAL_ita.md) | [日本語](USER_MANUAL_jpn.md) | [简体中文](USER_MANUAL_zho.md) | [Português](USER_MANUAL_por.md)

# SYNWAVE user and installation manual

**Nothing in SYNWAVE has been validated on hardware.** The server works on a simulated subsystem, nothing transmits and no action described here starts a transmission. This manual describes the latest published releases. To make a multiplex of internet radio stations step by step: [Create your multiplex](CREATE_MULTIPLEX.md).

## 1. The parts

| Part | Repository | What it is for |
|---|---|---|
| Server | SYNWAVE-SERVER | State, users, alarms, programme, RDS, updates; HTTP, WebSocket and MQTT |
| Studio | SYNWAVE-STUDIO | Operation and configuration in a web browser |
| Android app | SYNWAVE-ANDROID | Supervision and control from a phone or tablet |
| Watch app | SYNWAVE-WATCH-ANDROID | Status, alarms and alerts on a Wear OS watch |
| Wall screen | SYNWAVE-HMI | Local panel firmware for an ESP32-P4 touch display |
| Installer | SYNWAVE-OS | Installs server and Studio on a compute module |
| Operations | SYNWAVE-INFRA | Package signing, health check, backup |
| Source updater | SYNWAVE-UPDATER | Gets and updates the repositories on a work computer |

## 2. What you need

- To try it on one computer: Git and Node.js 22.13 or newer.
- To install it: a Raspberry Pi CM5 with Debian trixie (arm64), network access during the installation, and Python 3 and OpenSSL.
- Android app: Android 8.0 or newer. Watch app: Wear OS 3 (Android 11) or newer. Building them needs the Android SDK and a JDK.
- Source updater: Python 3.10 or newer.

## 3. Try it on one computer

Make a token and its digest. Only the digest is stored; keep the token.

```bash
node -e "const c=require('node:crypto');const t=c.randomBytes(32).toString('base64url');console.log(t, c.createHash('sha256').update(t).digest('hex'))"
```

Write a security file outside the repository with that digest:

```json
{
  "tokens": [
    { "actor": "maria", "role": "administrator", "token_sha256": "<SHA-256>" }
  ]
}
```

Start the server (it listens on `http://127.0.0.1:8470`):

```bash
git clone https://github.com/JuanenRac/SYNWAVE-SERVER.git
cd SYNWAVE-SERVER
npm ci
npm run build
SYNWAVE_SECURITY_FILE=/path/outside/the/repository/security.json \
SYNWAVE_DATA_DIR=/path/outside/the/repository/data \
SYNWAVE_ALLOWED_ORIGINS=http://127.0.0.1:5179 npm start
```

In another terminal, start Studio and open `http://127.0.0.1:5179`:

```bash
git clone https://github.com/JuanenRac/SYNWAVE-STUDIO.git
cd SYNWAVE-STUDIO
npm ci
npm run dev
```

## 4. Install on a compute module

The installer was rehearsed in a container, **not on a real machine**. Installing never enables RF.

One command installs the latest published releases, DAB+ station service included:

```bash
d=$(mktemp -d) && git clone -q --depth 1 https://github.com/JuanenRac/SYNWAVE-OS.git "$d" && sudo python3 "$d/tools/update_cm5.py" --lan --apply
```

By hand:

**Step 1.** On the machine, as your user:

```bash
sudo apt install python3 openssl
git clone https://github.com/JuanenRac/SYNWAVE-OS.git
git clone https://github.com/JuanenRac/SYNWAVE-INFRA.git
base=https://nodejs.org/dist/latest-v22.x
curl -fsSLO "$base/SHASUMS256.txt"
file="$(grep -o 'node-v22\.[0-9.]*-linux-arm64\.tar\.xz' SHASUMS256.txt)"
curl -fsSLO "$base/$file"
grep " $file\$" SHASUMS256.txt | sha256sum -c -
```

**Step 2.** Put into the folder `~/packages` the six files of the server and Studio releases: `synwave-server-X.Y.Z.tgz` and `synwave-studio-X.Y.Z.tgz`, each with its `.sha256` and `.sig`. The installer refuses unsigned packages. The public key of the signature of the published releases is `9f82f117a95f161e0aed3801250b510f038ca524f43d83624fc1273050c54bf0`; [how to check a download](https://github.com/JuanenRac/SYNWAVE-SERVER/blob/main/docs/VERIFYING_DOWNLOADS.md). To sign packages of your own, use your own key and `tools/sign_package.mjs` of SYNWAVE-SERVER.

**Step 3.** Verify, read the plan (second command, it changes nothing), then install. `<host>` is the name or address the browser will use. Leave out `--https-bind 0.0.0.0` if Studio must only be reached from the machine itself.

```bash
python3 SYNWAVE-OS/tools/manage_cm5.py verify --packages ~/packages --public-key <public key>
python3 SYNWAVE-OS/tools/install_cm5.py --packages ~/packages --public-host <host> --public-key <public key> \
  --node-archive "$PWD/$file" --node-sha256 "$(grep " $file\$" SHASUMS256.txt | cut -d ' ' -f 1)" --https --https-bind 0.0.0.0
sudo python3 SYNWAVE-OS/tools/install_cm5.py --packages ~/packages --public-host <host> --public-key <public key> \
  --node-archive "$PWD/$file" --node-sha256 "$(grep " $file\$" SHASUMS256.txt | cut -d ' ' -f 1)" --https --https-bind 0.0.0.0 --apply
```

Programs go to `/opt/synwave`, settings to `/etc/synwave` and data to `/var/lib/synwave/data`. The server stays on `127.0.0.1:8470`; Studio is served over HTTPS on port `8471` with a self-signed certificate, so the browser warns until you trust it (or give your own with `--tls-cert` and `--tls-key`). The firewall is not touched: open port 8471 yourself if you have one.

**Step 4.** Open `https://<host>:8471`, sign in with the token of the first administrator, create your users and delete the token file:

```bash
sudo cat /etc/synwave/first-admin-token
sudo rm /etc/synwave/first-admin-token
```

The phone and the watch can check the certificate by its fingerprint:

```bash
openssl x509 -in /etc/synwave/tls/server.crt -noout -fingerprint -sha256
```

## 5. Users and sign-in

There is no built-in user or password. An administrator creates users in the **Security** area of Studio (the server needs a data folder, which the installer sets).

| Role | Read | Acknowledge | Configure | Request RF mute | Clear faults | Change programme | Updates |
|---|---|---|---|---|---|---|---|
| viewer | yes | no | no | no | no | no | no |
| operator | yes | yes | no | yes | no | yes | no |
| engineer | yes | yes | yes | yes | no | yes | no |
| service | yes | yes | no | yes | yes | no | yes |
| administrator | yes | yes | no | yes | yes | no | yes |
| auditor | no | no | no | no | no | no | no |

The role `auditor` only reads the audit. Passwords have at least 10 characters. Each user can switch on two-step verification (a code from an authenticator application) in the Security area and gets ten single-use recovery codes, shown once. Keep them away from the phone with the authenticator. An administrator can reset the two-step verification of another user.

## 6. Using Studio

- **Header:** connection, transmitter state, RF condition, user, critical alarms and **Request RF mute**.
- **Dashboard:** transmitter status, time reference, health, active alarms, telemetry.
- **All outputs:** up to 8 FM stations and 4 DAB multiplexes at once, each switched on or off after a confirmation. All of it is simulated.
- **Broadcast:** the multiplex of internet radio stations ([guide](CREATE_MULTIPLEX.md)) and the multiplex file for the simulated DAB chain.
- **FM**, **DAB**, **Power amplifier** and **Power:** readings, marked when they are simulated; the output level by time of day (simulated output).
- **RF:** arming and going on air, only to a simulated supervisor and only when the server switches it on. **Analyzer:** what the RF analyzer received, with relative levels.
- **Programme**, **RDS**, **Settings**, **Nodes**, **Alarms**, **Maintenance**, **Security** and **Help**. Nothing is sent to an RDS encoder yet.
- **Profiles** are not implemented; **Validation**, **Sync** and **Network** are still empty. Themes and language are chosen in the header.

**Request RF mute** only mutes. The RF is shown as muted only when the confirmation arrives ("Confirmed by a reading"); any other answer means the RF may not be muted. Readings that stop arriving are shown as stale or unknown, never as good.

"Remember me in this browser" keeps the sign-in until you sign out; do not use it on a shared computer.

## 7. Android app

Download `SYNWAVE-ANDROID-<version>.apk` and its `.sha256` from the releases of SYNWAVE-ANDROID and install it, or build a test version and install it with USB debugging on:

```bash
git clone https://github.com/JuanenRac/SYNWAVE-ANDROID.git
cd SYNWAVE-ANDROID
./build.sh            # Windows: build.bat
adb install app/build/outputs/apk/debug/app-debug.apk
```

1. Open the app and write the server address with the port, for example `<host>:8471`. There are two fields: equipment network (Ethernet) and Wi-Fi of the screen.
2. With a self-signed certificate, write its SHA-256 fingerprint.
3. Sign in with user and password (and the one-time code), or enter a token, which only reads.

Pages: **Status** (with the request to mute RF), **Programme**, **Alarms**, **Settings** and **System** (updates and backup for the roles that may). Every order asks for confirmation and none is kept to be sent later. "Remember me" is off by default. Plain `http://` is only accepted to a private network address and is not encrypted. The app can optionally notify new error and critical alarms, only while it is open. It also has **All outputs** (8 FM and 4 DAB), **Spectrum**, the DAB+ stations page, history and the page to arm and go on air (simulated).

## 8. Watch app

Download `SYNWAVE-WATCH-ANDROID-<version>.apk` from its releases, or build it:

```bash
git clone https://github.com/JuanenRac/SYNWAVE-WATCH-ANDROID.git
cd SYNWAVE-WATCH-ANDROID
./build.sh            # Windows: build.bat
adb install wear/build/outputs/apk/debug/wear-debug.apk
```

The watch signs in with a user and password, a token, or takes the session of the phone: in the phone app, **Send this session to the watch**. The phone needs the certificate fingerprint saved, and both apps must be signed with the same key (the published ones are). Before signing in it shows the certificate fingerprint: compare it with the one of the server.

It shows the transmitter state, the mute request and the active alarms, can acknowledge alarms when the role allows it and has a **STOP** button that asks for confirmation. It cannot arm, go on air or touch configuration or faults. Alerts with the app closed are optional and check about every 15 minutes. **It is not a safety alarm.**

## 9. Wall screen

On a bench, only this has been seen: written to a display over USB, the firmware starts, shows its pages and the display responds. The network, the USB link and the updates have **not been checked on a display**. It is built for the Guition JC1060P470C (ESP32-P4). Download `synwave-hmi-<version>-esp32p4-complete.bin` from the releases of SYNWAVE-HMI and write it (this erases the display):

```bash
python -m esptool --chip esp32p4 -p <port> -b 460800 write-flash 0x0 synwave-hmi-<version>-esp32p4-complete.bin
```

On the display choose the language in **Settings** and, in **Network**, the data source: USB link (default, state and mute only) or the network server, with its address, the token of an `operator` (`engineer` to change technical settings and the multiplex) and the pairing of its certificate by fingerprint. Set the technician code on the **Update** page during installation. On the computer side the USB link is served by `synwave-hmi-link` of SYNWAVE-HMI or by `hmi-bridge` of SYNWAVE-SERVER (off as shipped, see `docs/HMI_USB.md` there); run one of the two, never both.

## 10. Updates

Every package must carry a valid signature. All automatic ways are off until you switch them on, and nothing is installed without a person ordering it.

### From Studio or the Android app

Switch the updates on once on the machine:

```bash
sudoedit /etc/synwave/update.env          # SYNWAVE_UPDATE_PUBLIC_KEY, SYNWAVE_UPDATE_GITHUB=1, SYNWAVE_UPDATE_UPLOAD=1
sudoedit /etc/synwave/update-agent.env    # SYNWAVE_UPDATE_PUBLIC_KEY, SYNWAVE_AGENT_ENABLED=1
sudo systemctl enable --now synwave-update.path
sudo systemctl restart synwave-server
```

Then, as `service` or `administrator`, in **Maintenance**: get the newest release from GitHub, or upload a package and its signature; check what is shown, and install now (Studio can also set a time). Each installation is confirmed twice, needs the transmitter confirmed muted and disarmed, and leaves it muted. If the new version does not answer, the previous one is put back. You can also go back to the previous version.

### From the command line

Put the newer signed packages in `~/packages` and run the install command of section 4 again (`--node-archive` is only needed to change Node.js). To go back:

```bash
python3 SYNWAVE-OS/tools/manage_cm5.py rollback
sudo python3 SYNWAVE-OS/tools/manage_cm5.py rollback --apply
```

### Wall screen

On the **Update** page: from GitHub, or "Receive a package" and send it with `tools/send_package.py` of SYNWAVE-HMI. The technician code is required. An image that does not stay up is rolled back at the next restart.

### Android and watch

The applications do not update themselves: download the new APK and install it over the old one.

### Sources on a work computer

SYNWAVE-UPDATER clones, builds and updates one repository at a time. No repository is updated without you choosing it.

```bash
git clone https://github.com/JuanenRac/SYNWAVE-UPDATER.git
cd SYNWAVE-UPDATER
python3 -m venv .venv
.venv/bin/pip install -e ".[gui]"     # Windows: .venv\Scripts\pip
./run.sh                              # Windows: run.bat
./run.sh --cli status
./run.sh --cli install SYNWAVE-SERVER
./run.sh --cli update SYNWAVE-SERVER
```

## 11. Backup, health check and removal

The backup of the machine is **not encrypted** and holds keys: keep it as carefully as the machine.

```bash
sudo systemctl stop synwave-server
sudo python3 SYNWAVE-INFRA/scripts/backup_machine.py create /root/synwave-all.tgz --data
sudo systemctl start synwave-server
python3 SYNWAVE-INFRA/scripts/backup_machine.py check /root/synwave-all.tgz
```

Restore:

```bash
sudo systemctl stop synwave-server
sudo python3 SYNWAVE-INFRA/scripts/backup_machine.py restore /root/synwave-all.tgz --apply
sudo systemctl restart synwave-server synwave-web
```

The server also offers its own encrypted backup in **Maintenance** (passphrase of 12 characters or more). Restoring it needs the transmitter muted and disarmed and ends every session.

Health check (changes nothing):

```bash
sudo python3 SYNWAVE-INFRA/scripts/doctor.py --online
```

Remove the programs; settings and data stay unless you add `--purge`:

```bash
python3 SYNWAVE-OS/tools/manage_cm5.py uninstall
sudo python3 SYNWAVE-OS/tools/manage_cm5.py uninstall --apply
```

## 12. Safety

- A muted or disarmed state shown by software is not a safety device. The independent hardware inhibit is the final authority.
- A missing or old value means unknown.
- Do not connect an antenna, amplifier or any RF load on the strength of this software: none of it has been validated on hardware.
- Operating a transmitter needs a licence in your country.

## 13. If something fails

| Symptom | What to check |
|---|---|
| Cannot sign in | The token digest or user; after 10 wrong attempts in a minute, wait a minute |
| Studio gets no live events | `SYNWAVE_ALLOWED_ORIGINS` must hold the address of Studio |
| The server does not start | A setting with a value it does not understand; read `sudo journalctl -u synwave-server` |
| The installer refuses the packages | Missing `.sha256` or `.sig`, or another public key |
| The app does not connect | Port 8471 open, address with port, correct certificate fingerprint |
| Update refused | Read the reason shown: updates off, no public key, bad signature, or transmitter not quiet |
