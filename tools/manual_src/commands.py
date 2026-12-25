# =============================================================================
# SYNWAVE - tools/manual_src/commands.py
# Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>
# GPL-3.0-or-later - see LICENSE
# =============================================================================
"""The command blocks of the manual: (shell, lines), the same in every language."""
from __future__ import annotations

BLOCKS = {
    "dev_token": ("bash", r"""
node -e "const c=require('node:crypto');const t=c.randomBytes(32).toString('base64url');console.log(t, c.createHash('sha256').update(t).digest('hex'))"
"""),
    "dev_security": ("json", r"""
{
  "tokens": [
    { "actor": "maria", "role": "administrator", "token_sha256": "<SHA-256>" }
  ]
}
"""),
    "dev_server": ("bash", r"""
git clone https://github.com/JuanenRac/SYNWAVE-SERVER.git
cd SYNWAVE-SERVER
npm ci
npm run build
SYNWAVE_SECURITY_FILE=/path/outside/the/repository/security.json \
SYNWAVE_DATA_DIR=/path/outside/the/repository/data \
SYNWAVE_ALLOWED_ORIGINS=http://127.0.0.1:5179 npm start
"""),
    "dev_studio": ("bash", r"""
git clone https://github.com/JuanenRac/SYNWAVE-STUDIO.git
cd SYNWAVE-STUDIO
npm ci
npm run dev
"""),
    "os_fetch": ("bash", r"""
sudo apt install python3 openssl
git clone https://github.com/JuanenRac/SYNWAVE-OS.git
git clone https://github.com/JuanenRac/SYNWAVE-INFRA.git
base=https://nodejs.org/dist/latest-v22.x
curl -fsSLO "$base/SHASUMS256.txt"
file="$(grep -o 'node-v22\.[0-9.]*-linux-arm64\.tar\.xz' SHASUMS256.txt)"
curl -fsSLO "$base/$file"
grep " $file\$" SHASUMS256.txt | sha256sum -c -
"""),
    "os_install": ("bash", r"""
python3 SYNWAVE-OS/tools/manage_cm5.py verify --packages ~/packages --public-key <public key>
python3 SYNWAVE-OS/tools/install_cm5.py --packages ~/packages --public-host <host> --public-key <public key> \
  --node-archive "$PWD/$file" --node-sha256 "$(grep " $file\$" SHASUMS256.txt | cut -d ' ' -f 1)" --https --https-bind 0.0.0.0
sudo python3 SYNWAVE-OS/tools/install_cm5.py --packages ~/packages --public-host <host> --public-key <public key> \
  --node-archive "$PWD/$file" --node-sha256 "$(grep " $file\$" SHASUMS256.txt | cut -d ' ' -f 1)" --https --https-bind 0.0.0.0 --apply
"""),
    "os_token": ("bash", r"""
sudo cat /etc/synwave/first-admin-token
sudo rm /etc/synwave/first-admin-token
"""),
    "fingerprint": ("bash", r"""
openssl x509 -in /etc/synwave/tls/server.crt -noout -fingerprint -sha256
"""),
    "android_build": ("bash", r"""
git clone https://github.com/JuanenRac/SYNWAVE-ANDROID.git
cd SYNWAVE-ANDROID
./build.sh            # Windows: build.bat
adb install app/build/outputs/apk/debug/app-debug.apk
"""),
    "watch_build": ("bash", r"""
git clone https://github.com/JuanenRac/SYNWAVE-WATCH-ANDROID.git
cd SYNWAVE-WATCH-ANDROID
./build.sh            # Windows: build.bat
adb install wear/build/outputs/apk/debug/wear-debug.apk
"""),
    "hmi_flash": ("bash", r"""
python -m esptool --chip esp32p4 -p <port> -b 460800 write-flash 0x0 synwave-hmi-<version>-esp32p4-complete.bin
"""),
    "update_env": ("bash", r"""
sudoedit /etc/synwave/update.env          # SYNWAVE_UPDATE_PUBLIC_KEY, SYNWAVE_UPDATE_GITHUB=1, SYNWAVE_UPDATE_UPLOAD=1
sudoedit /etc/synwave/update-agent.env    # SYNWAVE_UPDATE_PUBLIC_KEY, SYNWAVE_AGENT_ENABLED=1
sudo systemctl enable --now synwave-update.path
sudo systemctl restart synwave-server
"""),
    "os_rollback": ("bash", r"""
python3 SYNWAVE-OS/tools/manage_cm5.py rollback
sudo python3 SYNWAVE-OS/tools/manage_cm5.py rollback --apply
"""),
    "updater": ("bash", r"""
git clone https://github.com/JuanenRac/SYNWAVE-UPDATER.git
cd SYNWAVE-UPDATER
python3 -m venv .venv
.venv/bin/pip install -e ".[gui]"     # Windows: .venv\Scripts\pip
./run.sh                              # Windows: run.bat
./run.sh --cli status
./run.sh --cli install SYNWAVE-SERVER
./run.sh --cli update SYNWAVE-SERVER
"""),
    "backup": ("bash", r"""
sudo systemctl stop synwave-server
sudo python3 SYNWAVE-INFRA/scripts/backup_machine.py create /root/synwave-all.tgz --data
sudo systemctl start synwave-server
python3 SYNWAVE-INFRA/scripts/backup_machine.py check /root/synwave-all.tgz
"""),
    "restore": ("bash", r"""
sudo systemctl stop synwave-server
sudo python3 SYNWAVE-INFRA/scripts/backup_machine.py restore /root/synwave-all.tgz --apply
sudo systemctl restart synwave-server synwave-web
"""),
    "doctor": ("bash", r"""
sudo python3 SYNWAVE-INFRA/scripts/doctor.py --online
"""),
    "uninstall": ("bash", r"""
python3 SYNWAVE-OS/tools/manage_cm5.py uninstall
sudo python3 SYNWAVE-OS/tools/manage_cm5.py uninstall --apply
"""),
}

# The blocks of the guide "create your multiplex".
BLOCKS.update({
    "mux_install": ("bash", r"""
d=$(mktemp -d) && git clone -q --depth 1 https://github.com/JuanenRac/SYNWAVE-OS.git "$d" && sudo python3 "$d/tools/update_cm5.py" --lan --apply
"""),
    "mux_private": ("bash", r"""
sudoedit /etc/synwave/stations.conf      # private_networks = 192.168.1.0/24
sudo systemctl restart synwave-stations
"""),
    "mux_check": ("bash", r"""
systemctl status synwave-stations
sudo synwave-tools inspector /var/lib/synwave-stations/chain/out.eti
"""),
    "mux_receive": ("bash", r"""
sudo apt install netcat-openbsd      # once
timeout 20 nc 127.0.0.1 9100 > ~/synwave.edi
synwave-tools receiver ~/synwave.edi --list
synwave-tools receiver ~/synwave.edi --service "<name>" --wav ~/synwave.wav --meter
"""),
    "mux_listen": ("bash", r"""
aplay ~/synwave.wav
nc 127.0.0.1 9100 | synwave-tools receiver - --service "<name>" --pcm - | aplay -f S16_LE -r 48000 -c 2
"""),
    "mux_player": ("bash", r"""
git clone --depth 1 https://github.com/JuanenRac/SYNWAVE-TOOLS.git
sudo apt install libfaad2            # once, for DAB+ sound
PYTHONPATH=SYNWAVE-TOOLS/src python3 -m synwave_tools.player tcp://127.0.0.1:9100
"""),
    "mux_screen_token": ("bash", r"""
python3 -c 'import secrets,hashlib; t=secrets.token_urlsafe(32); print(t, hashlib.sha256(t.encode()).hexdigest())'
sudoedit /etc/synwave/security.json      # "tokens": {"actor": "screen", "role": "engineer", "token_sha256": "<SHA-256>"}
sudo systemctl restart synwave-server
"""),
})
