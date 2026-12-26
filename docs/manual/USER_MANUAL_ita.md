<!-- =============================================================================
SYNWAVE - user documentation
Copyright (C) JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>
GPL-3.0-or-later - see LICENSE
Written by tools/make_manual.py - edit tools/manual_src, not this file.
============================================================================= -->

[English](USER_MANUAL.md) | [Español](USER_MANUAL_spa.md) | [Deutsch](USER_MANUAL_deu.md) | [Français](USER_MANUAL_fra.md) | **Italiano** | [日本語](USER_MANUAL_jpn.md) | [简体中文](USER_MANUAL_zho.md) | [Português](USER_MANUAL_por.md)

# Manuale d'uso e installazione di SYNWAVE

**Nulla di SYNWAVE è stato validato su hardware.** Il server lavora su un sottosistema simulato, nulla trasmette e nessuna azione descritta qui avvia una trasmissione. Questo manuale descrive le ultime versioni pubblicate. Per creare passo per passo un multiplex di radio via internet: [Crea il tuo multiplex](CREATE_MULTIPLEX_ita.md).

## 1. Le parti

| Parte | Repository | A cosa serve |
|---|---|---|
| Server | SYNWAVE-SERVER | Stato, utenti, allarmi, palinsesto, RDS, aggiornamenti; HTTP, WebSocket e MQTT |
| Studio | SYNWAVE-STUDIO | Uso e configurazione da un browser web |
| App Android | SYNWAVE-ANDROID | Supervisione e controllo da telefono o tablet |
| App per orologio | SYNWAVE-WATCH-ANDROID | Stato, allarmi e avvisi su un orologio Wear OS |
| Schermo a parete | SYNWAVE-HMI | Firmware del pannello locale per un display touch ESP32-P4 |
| Installatore | SYNWAVE-OS | Installa server e Studio su un modulo di calcolo |
| Gestione | SYNWAVE-INFRA | Firma dei pacchetti, controllo di salute, copia di sicurezza |
| Aggiornatore dei sorgenti | SYNWAVE-UPDATER | Scarica e aggiorna i repository su un computer di lavoro |

## 2. Cosa serve

- Per provarlo su un computer: Git e Node.js 22.13 o successivo.
- Per installarlo: un Raspberry Pi CM5 con Debian trixie (arm64), rete durante l'installazione, Python 3 e OpenSSL.
- App Android: Android 8.0 o successivo. App per orologio: Wear OS 3 (Android 11) o successivo. Per compilarle servono l'SDK Android e un JDK.
- Aggiornatore dei sorgenti: Python 3.10 o successivo.

## 3. Provarlo su un computer

Crea un token e la sua impronta. Si conserva solo l'impronta; tieni il token.

```bash
node -e "const c=require('node:crypto');const t=c.randomBytes(32).toString('base64url');console.log(t, c.createHash('sha256').update(t).digest('hex'))"
```

Scrivi fuori dal repository un file di sicurezza con quell'impronta:

```json
{
  "tokens": [
    { "actor": "maria", "role": "administrator", "token_sha256": "<SHA-256>" }
  ]
}
```

Avvia il server (ascolta su `http://127.0.0.1:8470`):

```bash
git clone https://github.com/JuanenRac/SYNWAVE-SERVER.git
cd SYNWAVE-SERVER
npm ci
npm run build
SYNWAVE_SECURITY_FILE=/path/outside/the/repository/security.json \
SYNWAVE_DATA_DIR=/path/outside/the/repository/data \
SYNWAVE_ALLOWED_ORIGINS=http://127.0.0.1:5179 npm start
```

In un altro terminale avvia Studio e apri `http://127.0.0.1:5179`:

```bash
git clone https://github.com/JuanenRac/SYNWAVE-STUDIO.git
cd SYNWAVE-STUDIO
npm ci
npm run dev
```

## 4. Installazione su un modulo di calcolo

L'installatore è stato provato in un contenitore, **non su una macchina reale**. L'installazione non abilita mai la RF.

Un solo comando installa le ultime versioni pubblicate, compreso il servizio delle stazioni DAB+:

```bash
d=$(mktemp -d) && git clone -q --depth 1 https://github.com/JuanenRac/SYNWAVE-OS.git "$d" && sudo python3 "$d/tools/update_cm5.py" --lan --apply
```

A mano:

**Passo 1.** Sulla macchina, con il tuo utente:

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

**Passo 2.** Metti nella cartella `~/packages` i sei file delle versioni di server e Studio: `synwave-server-X.Y.Z.tgz` e `synwave-studio-X.Y.Z.tgz`, ciascuno con il suo `.sha256` e `.sig`. L'installatore rifiuta i pacchetti non firmati. La chiave pubblica della firma delle versioni pubblicate è `9f82f117a95f161e0aed3801250b510f038ca524f43d83624fc1273050c54bf0`; [come verificare un download](https://github.com/JuanenRac/SYNWAVE-SERVER/blob/main/docs/VERIFYING_DOWNLOADS.md). Per firmare pacchetti propri, usa la tua chiave e `tools/sign_package.mjs` di SYNWAVE-SERVER.

**Passo 3.** Verifica, leggi il piano (secondo comando, non cambia nulla), poi installa. `<host>` è il nome o l'indirizzo che userà il browser. Togli `--https-bind 0.0.0.0` se Studio deve essere raggiungibile solo dalla macchina stessa.

```bash
python3 SYNWAVE-OS/tools/manage_cm5.py verify --packages ~/packages --public-key <public key>
python3 SYNWAVE-OS/tools/install_cm5.py --packages ~/packages --public-host <host> --public-key <public key> \
  --node-archive "$PWD/$file" --node-sha256 "$(grep " $file\$" SHASUMS256.txt | cut -d ' ' -f 1)" --https --https-bind 0.0.0.0
sudo python3 SYNWAVE-OS/tools/install_cm5.py --packages ~/packages --public-host <host> --public-key <public key> \
  --node-archive "$PWD/$file" --node-sha256 "$(grep " $file\$" SHASUMS256.txt | cut -d ' ' -f 1)" --https --https-bind 0.0.0.0 --apply
```

I programmi vanno in `/opt/synwave`, le impostazioni in `/etc/synwave` e i dati in `/var/lib/synwave/data`. Il server resta su `127.0.0.1:8470`; Studio è servito in HTTPS sulla porta `8471` con un certificato autofirmato, quindi il browser avvisa finché non lo accetti (oppure fornisci il tuo con `--tls-cert` e `--tls-key`). Il firewall non viene toccato: se ne hai uno, apri tu la porta 8471.

**Passo 4.** Apri `https://<host>:8471`, entra con il token del primo amministratore, crea i tuoi utenti e cancella il file del token:

```bash
sudo cat /etc/synwave/first-admin-token
sudo rm /etc/synwave/first-admin-token
```

Telefono e orologio possono controllare il certificato dalla sua impronta:

```bash
openssl x509 -in /etc/synwave/tls/server.crt -noout -fingerprint -sha256
```

## 5. Utenti e accesso

Non esistono utenti né password predefiniti. Un amministratore crea gli utenti nell'area **Sicurezza** di Studio (il server richiede una cartella dati, che l'installatore configura).

| Ruolo | Leggere | Riconoscere | Configurare | Silenziare RF | Cancellare guasti | Cambiare palinsesto | Aggiornare |
|---|---|---|---|---|---|---|---|
| viewer | sì | no | no | no | no | no | no |
| operator | sì | sì | no | sì | no | sì | no |
| engineer | sì | sì | sì | sì | no | sì | no |
| service | sì | sì | no | sì | sì | no | sì |
| administrator | sì | sì | no | sì | sì | no | sì |
| auditor | no | no | no | no | no | no | no |

Il ruolo `auditor` legge soltanto l'audit. Le password hanno almeno 10 caratteri. Ogni utente può attivare la verifica in due passaggi (codice di un'app di autenticazione) nell'area Sicurezza e riceve dieci codici di recupero monouso, mostrati una sola volta. Conservali lontano dal telefono con l'app. Un amministratore può azzerare la verifica di un altro utente.

## 6. Usare Studio

- **Intestazione:** connessione, stato del trasmettitore, condizione RF, utente, allarmi critici e **Richiedi silenziamento RF**.
- **Pannello:** stato del trasmettitore, riferimento di tempo, salute, allarmi attivi, telemetria.
- **Tutte le uscite:** fino a 8 stazioni FM e 4 multiplex DAB insieme, ciascuno acceso o spento dopo conferma. Tutto è simulato.
- **Trasmissione:** il multiplex delle radio via internet ([guida](CREATE_MULTIPLEX_ita.md)) e il file del multiplex della catena DAB simulata.
- **FM**, **DAB**, **Amplificatore** e alimentazione: le letture, segnalate quando sono simulate; il livello di uscita in base all'ora (uscita simulata).
- **RF:** armare e andare in onda, solo verso un supervisore simulato e solo se il server lo attiva. **Analizzatore:** ciò che ha ricevuto l'analizzatore RF, con livelli relativi.
- **Programmazione**, **RDS**, **Impostazioni**, nodi, **Allarmi**, manutenzione, **Sicurezza** e **Guida**. A un codificatore RDS non viene ancora inviato nulla.
- I profili non sono realizzati; le aree di convalida, sincronizzazione e rete sono ancora vuote. Tema e lingua si scelgono nell'intestazione.

**Richiedi silenziamento RF** silenzia soltanto. La RF risulta silenziata solo quando arriva la conferma; qualsiasi altra risposta significa che potrebbe non esserlo. Le letture che smettono di arrivare appaiono vecchie o sconosciute, mai buone.

"Ricordami in questo browser" mantiene l'accesso finché non esci; non usarlo su un computer condiviso.

## 7. App Android

Scarica `SYNWAVE-ANDROID-<version>.apk` e il suo `.sha256` dalle versioni pubblicate di SYNWAVE-ANDROID e installalo, oppure compila una versione di prova e installala con il debug USB attivo:

```bash
git clone https://github.com/JuanenRac/SYNWAVE-ANDROID.git
cd SYNWAVE-ANDROID
./build.sh            # Windows: build.bat
adb install app/build/outputs/apk/debug/app-debug.apk
```

1. Apri l'app e scrivi l'indirizzo del server con la porta, per esempio `<host>:8471`. Ci sono due campi: rete dell'apparato (Ethernet) e Wi-Fi dello schermo.
2. Con un certificato autofirmato, scrivi la sua impronta SHA-256.
3. Entra con utente e password (e il codice monouso), oppure inserisci un token, che permette solo di leggere.

Pagine: **Stato** (con la richiesta di silenziamento RF), **Programmazione**, **Allarmi**, **Impostazioni** e **Sistema** (aggiornamenti e copia per i ruoli autorizzati). Ogni ordine chiede conferma e nessuno viene conservato per inviarlo più tardi. "Ricordami" è disattivato di norma. Il semplice `http://` è accettato solo verso un indirizzo di rete privata e non è cifrato. L'app può, se attivato, segnalare nuovi allarmi di errore e critici, solo mentre è aperta. Ha anche **Tutte le uscite** (8 FM e 4 DAB), lo spettro, la pagina delle stazioni DAB+, lo storico e la pagina per armare e trasmettere (simulato).

## 8. App per orologio

Scarica `SYNWAVE-WATCH-ANDROID-<version>.apk` dalle sue versioni pubblicate, oppure compilala:

```bash
git clone https://github.com/JuanenRac/SYNWAVE-WATCH-ANDROID.git
cd SYNWAVE-WATCH-ANDROID
./build.sh            # Windows: build.bat
adb install wear/build/outputs/apk/debug/wear-debug.apk
```

L'orologio entra con utente e password, con un token, oppure prende la sessione del telefono: nell'app del telefono, **Invia questa sessione all'orologio**. Il telefono deve avere salvato l'impronta del certificato e le due app devono essere firmate con la stessa chiave (quelle pubblicate lo sono). Prima dell'accesso mostra l'impronta: confrontala con quella del server.

Mostra lo stato del trasmettitore, la richiesta di silenziamento e gli allarmi attivi, può riconoscere allarmi se il ruolo lo permette e ha un pulsante **STOP** che chiede conferma. Non può armare, andare in onda né toccare configurazione o guasti. Gli avvisi ad app chiusa sono facoltativi e controllano circa ogni 15 minuti. **Non è un allarme di sicurezza.**

## 9. Schermo a parete

Su hardware è stato provato solo questo: il firmware scritto su uno schermo via USB viene mostrato e lo schermo risponde. Le pagine, il tocco, la rete, il collegamento USB e gli aggiornamenti **non sono stati verificati su uno schermo**. È compilato per la Guition JC1060P470C (ESP32-P4). Scarica `synwave-hmi-<version>-esp32p4-complete.bin` dalle versioni pubblicate di SYNWAVE-HMI e scrivilo (questo cancella lo schermo):

```bash
python -m esptool --chip esp32p4 -p <port> -b 460800 write-flash 0x0 synwave-hmi-<version>-esp32p4-complete.bin
```

Sullo schermo scegli la lingua in **Impostazioni** e, in **Rete**, l'origine dei dati: collegamento USB (predefinito, solo stato e silenziamento) oppure il server di rete, con il suo indirizzo, il token di un `operator` (`engineer` per cambiare le impostazioni tecniche e il multiplex) e l'abbinamento del certificato tramite impronta. Imposta il codice tecnico nella pagina **Aggiorna** durante l'installazione. Dal lato del computer il collegamento USB è gestito da `synwave-hmi-link` di SYNWAVE-HMI oppure da `hmi-bridge` di SYNWAVE-SERVER (disattivato di serie, vedi lì `docs/HMI_USB.md`); usa uno dei due, mai entrambi.

## 10. Aggiornamenti

Ogni pacchetto deve avere una firma valida. Tutte le vie automatiche sono disattivate finché non le attivi e nulla si installa senza l'ordine di una persona.

### Da Studio o dall'app Android

Attiva una volta gli aggiornamenti sulla macchina:

```bash
sudoedit /etc/synwave/update.env          # SYNWAVE_UPDATE_PUBLIC_KEY, SYNWAVE_UPDATE_GITHUB=1, SYNWAVE_UPDATE_UPLOAD=1
sudoedit /etc/synwave/update-agent.env    # SYNWAVE_UPDATE_PUBLIC_KEY, SYNWAVE_AGENT_ENABLED=1
sudo systemctl enable --now synwave-update.path
sudo systemctl restart synwave-server
```

Poi, come `service` o `administrator`, in **Manutenzione**: prendi l'ultima versione da GitHub oppure carica un pacchetto con la firma; controlla quanto mostrato e installa subito (Studio permette anche di fissare un'ora). Ogni installazione si conferma due volte, richiede il trasmettitore con silenziamento confermato e disarmato, e lo lascia silenziato. Se la nuova versione non risponde si ripristina la precedente. Puoi anche tornare alla versione precedente.

### Da riga di comando

Metti i pacchetti firmati più recenti in `~/packages` ed esegui di nuovo il comando di installazione della sezione 4 (`--node-archive` serve solo per cambiare Node.js). Per tornare indietro:

```bash
python3 SYNWAVE-OS/tools/manage_cm5.py rollback
sudo python3 SYNWAVE-OS/tools/manage_cm5.py rollback --apply
```

### Schermo a parete

Nella pagina di aggiornamento: da GitHub, oppure "Receive a package" e invio con `tools/send_package.py` di SYNWAVE-HMI. Serve il codice tecnico. Un'immagine che non resta in funzione viene annullata al riavvio successivo.

### Android e orologio

Le app non si aggiornano da sole: scarica il nuovo APK e installalo sopra il precedente.

### Sorgenti su un computer di lavoro

SYNWAVE-UPDATER clona, compila e aggiorna un repository alla volta. Nessun repository viene aggiornato se non lo scegli tu.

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

## 11. Copia di sicurezza, controllo e rimozione

La copia della macchina **non è cifrata** e contiene chiavi: conservala con la stessa cura della macchina.

```bash
sudo systemctl stop synwave-server
sudo python3 SYNWAVE-INFRA/scripts/backup_machine.py create /root/synwave-all.tgz --data
sudo systemctl start synwave-server
python3 SYNWAVE-INFRA/scripts/backup_machine.py check /root/synwave-all.tgz
```

Ripristino:

```bash
sudo systemctl stop synwave-server
sudo python3 SYNWAVE-INFRA/scripts/backup_machine.py restore /root/synwave-all.tgz --apply
sudo systemctl restart synwave-server synwave-web
```

Il server offre anche una propria copia cifrata in **Manutenzione** (frase segreta di 12 caratteri o più). Il ripristino richiede il trasmettitore silenziato e disarmato e chiude tutte le sessioni.

Controllo di salute (non cambia nulla):

```bash
sudo python3 SYNWAVE-INFRA/scripts/doctor.py --online
```

Rimozione dei programmi; impostazioni e dati restano, salvo con `--purge`:

```bash
python3 SYNWAVE-OS/tools/manage_cm5.py uninstall
sudo python3 SYNWAVE-OS/tools/manage_cm5.py uninstall --apply
```

## 12. Sicurezza

- Uno stato silenziato o disarmato mostrato dal software non è un dispositivo di sicurezza. L'ultima parola spetta al blocco hardware indipendente.
- Un valore mancante o vecchio significa sconosciuto.
- Non collegare antenna, amplificatore o carico RF fidandoti di questo software: nulla è stato validato su hardware.
- Far funzionare un trasmettitore richiede una licenza nel tuo paese.

## 13. Se qualcosa non va

| Sintomo | Cosa controllare |
|---|---|
| Non riesco a entrare | L'impronta del token o l'utente; dopo 10 tentativi errati in un minuto, attendi un minuto |
| Studio non riceve eventi in diretta | `SYNWAVE_ALLOWED_ORIGINS` deve contenere l'indirizzo di Studio |
| Il server non parte | Un'impostazione con un valore non compreso; leggi `sudo journalctl -u synwave-server` |
| L'installatore rifiuta i pacchetti | Manca `.sha256` o `.sig`, o la chiave pubblica è diversa |
| L'app non si collega | Porta 8471 aperta, indirizzo con porta, impronta corretta |
| Aggiornamento rifiutato | Leggi il motivo: disattivato, nessuna chiave pubblica, firma errata o trasmettitore non silenziato e disarmato |
