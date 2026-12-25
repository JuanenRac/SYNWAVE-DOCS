<!-- =============================================================================
SYNWAVE - user documentation
Copyright (C) JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>
GPL-3.0-or-later - see LICENSE
Written by tools/make_manual.py - edit tools/manual_src, not this file.
============================================================================= -->

[English](CREATE_MULTIPLEX.md) | [Español](CREATE_MULTIPLEX_spa.md) | [Deutsch](CREATE_MULTIPLEX_deu.md) | [Français](CREATE_MULTIPLEX_fra.md) | **Italiano** | [日本語](CREATE_MULTIPLEX_jpn.md) | [简体中文](CREATE_MULTIPLEX_zho.md) | [Português](CREATE_MULTIPLEX_por.md)

# Crea il tuo multiplex

Questa guida crea passo per passo un multiplex DAB+ di radio via internet, con SYNWAVE-STUDIO (un browser web) o con lo schermo SYNWAVE-HMI.

**È software con audio reale. Non c'è uscita radio: non si trasmette nulla.** Il risultato è un file ETI e un flusso EDI. È stato provato su un Raspberry Pi CM5 con dieci stazioni: il file ETI è cresciuto ed è ricominciato a 100 MB, e tre stazioni decodificate con il ricevitore software avevano audio. Non è stato provato con un ricevitore DAB né con un trasmettitore, e la modifica dallo schermo solo nel suo simulatore.

È un solo multiplex, separato dalle quattro uscite DAB del server (pagina **Tutte le uscite**), che sono simulate.

## 1. Cosa serve

| Parte | Versione | Cosa fa |
|---|---|---|
| SYNWAVE-SERVER | 0.0.8 o successiva | Utenti e comandi di Studio e dello schermo |
| SYNWAVE-STUDIO | 0.0.7 o successiva | L'editor nel browser |
| SYNWAVE-MUX | 0.0.7 o successiva | Il servizio delle stazioni: riceve i flussi, li codifica e li multiplexa |
| SYNWAVE-HMI (facoltativo) | 0.0.6 o successiva | L'editor su uno schermo tattile |
| SYNWAVE-TOOLS | 0.0.4 o successiva | L'ispettore del flusso e il ricevitore software (comando `synwave-tools`), installati dallo stesso comando |

- Un Raspberry Pi CM5 con Debian trixie (arm64) e accesso a Internet, con `git`, `python3` e `openssl`.
- In quella prova con dieci stazioni il servizio delle stazioni ha usato circa due dei quattro core della CM5 e 1,5 GB di memoria. Più stazioni richiedono di più.
- Gli indirizzi dei flussi (`http` o `https`) che hai il permesso di usare.

## 2. Installare

Sulla macchina, un solo comando installa le ultime versioni pubblicate, con server, Studio e servizio delle stazioni:

```bash
d=$(mktemp -d) && git clone -q --depth 1 https://github.com/JuanenRac/SYNWAVE-OS.git "$d" && sudo python3 "$d/tools/update_cm5.py" --lan --apply
```

Termina con `CHECK=PASS` o `CHECK=FAIL`. Poi leggi il token del primo amministratore, apri `https://<host>:8471`, entra con quello, crea il tuo utente con il ruolo **Ingegnere** in **Sicurezza** ed elimina il file del token:

```bash
sudo cat /etc/synwave/first-admin-token
sudo rm /etc/synwave/first-admin-token
```

Il certificato è autofirmato, quindi il browser avvisa finché non lo accetti. `--lan` apre Studio alla tua rete; non aprirlo mai a Internet.

Il servizio delle stazioni parte con **dieci stazioni di esempio solo per prove di laboratorio**. Audio e loghi appartengono alle rispettive emittenti: non diffonderli e non trasmetterli.

## 3. Capacità

Un multiplex ha 864 unità di capacità (CU) e il servizio accetta al massimo 32 stazioni. Con DAB+ e protezione 3-A (di fabbrica):

| Bit rate (kbit/s) | CU per stazione | Stazioni di quel bit rate che ci stanno |
|---|---|---|
| 32 | 24 | 32 |
| 48 | 36 | 24 |
| 64 | 48 | 18 |
| 80 | 60 | 14 |
| 96 (di fabbrica) | 72 | 12 |
| 128 | 96 | 9 |

Un multiplex che non ci sta viene rifiutato.

## 4. Con Studio

Apri **Trasmissione** e, se compaiono le due schede, **Stazioni in diretta**. Serve il ruolo Ingegnere o Amministratore. Le modifiche si applicano subito.

1. **Inizia da vuoto:** premi **Nuovo multiplex**, poi **Inizia da vuoto** e conferma. Per conservare prima gli esempi, scrivi un nome e premi **Salva come**.
2. **Dagli un nome:** **Modifica il nome del multiplex**: nome (fino a 16 caratteri, senza accenti), nome breve (8), identificativo EId (4 cifre esadecimali) e codice paese ECC (2). `E5F0` ed `E2`, i valori forniti, sono identificativi di laboratorio della Spagna; un multiplex reale usa quelli assegnati.
3. **Prova un flusso:** **Prova uno stream prima di aggiungerlo** ne mostra il livello prima che entri nel multiplex.
4. **Aggiungilo:** **+ Aggiungi stazione**. Bastano nome e indirizzo del flusso; il nome sul ricevitore, quello breve e l'identificativo del servizio si ricavano dal nome. Puoi anche indicare un indirizzo di riserva, un file di ripiego, il testo per quando il flusso non invia un titolo, tipo di programma, lingua, DAB+ o DAB (MPEG Layer II), modo dei canali, bit rate, protezione e logo. Premi **Salva**. Ripeti per ogni stazione.
5. **Controlla:** ogni scheda mostra gli indicatori di livello, il titolo del flusso, la sorgente in onda e gli allarmi. **Ascolta qui** la riproduce nel browser.
6. **Ordina e regola:** le frecce cambiano l'ordine; **Sottocanali** mostra quanto occupa ogni servizio.
7. **Conservalo:** apri **Multiplex salvati**, scrivi un nome e premi **Salva come**. Un multiplex salvato è una copia: cambia solo quando lo salvi di nuovo.
8. **Uscite:** **Uscite ETI ed EDI** mostra dove vanno e aggiunge altre destinazioni EDI via UDP o TCP (spente finché non le aggiungi). **Ferma l'uscita** e **Avvia l'uscita** fermano e avviano il multiplexer.

Cambiare nomi, ordine o bit rate riavvia il multiplexer e interrompe l'uscita per alcuni secondi; Studio chiede prima. Ogni funzione dell'editor si può disattivare in **Funzioni**.

Un flusso della tua rete viene rifiutato finché non lo permetti:

```bash
sudoedit /etc/synwave/stations.conf      # private_networks = 192.168.1.0/24
sudo systemctl restart synwave-stations
```

**Sorgenti e codifica.** Ogni stazione prende un flusso `http` o `https` (MP3, AAC o Ogg, una lista `.pls` o `.m3u`, oppure HLS), poi l'indirizzo di riserva, poi il file di riserva; se nulla suona c'è silenzio e un allarme. È codificata in DAB+ (o DAB, MPEG Layer II) con ODR-AudioEnc e ODR-PadEnc, programmi di Opendigitalradio installati dall'archivio Debian, oppure con un comando proprio (`encoder = custom` in `/etc/synwave/stations.conf`). La sonorità è uniformata verso -23 LUFS, con un interruttore per ogni stazione. Il titolo del flusso esce come etichetta dinamica e il logo come diapositiva.

## 5. Verificare senza ricevitore

1. **In Studio o sullo schermo:** ogni stazione mostra i suoi livelli, il titolo del flusso e la sorgente in riproduzione, senza allarmi. Questo misura l'audio che entra nel codificatore, non ciò che esce dal multiplex.

2. **Il flusso:** il multiplexer scrive `out.eti` e `out.edi` in `/var/lib/synwave-stations/chain` (ciascuno ricomincia a 100 MB; per leggerli serve `sudo`) e fornisce ETI in diretta su `127.0.0.1:9101` ed EDI su `127.0.0.1:9100` (solo dalla macchina stessa). L'ispettore elenca l'ensemble, i suoi servizi, i sottocanali e gli errori:

```bash
systemctl status synwave-stations
sudo synwave-tools inspector /var/lib/synwave-stations/chain/out.eti
```

3. **L'audio:** il ricevitore software prende il flusso del multiplex, non un segnale via radio, elenca i servizi e ne decodifica uno. Registra 20 secondi di EDI, elenca i servizi e scrivine uno in un file WAV. `<name>` è quello mostrato da `--list` (il nome sul ricevitore, fino a 16 caratteri). Il taglio all'inizio e alla fine della registrazione può risultare come errore EDI.

```bash
sudo apt install netcat-openbsd      # once
timeout 20 nc 127.0.0.1 9100 > ~/synwave.edi
synwave-tools receiver ~/synwave.edi --list
synwave-tools receiver ~/synwave.edi --service "<name>" --wav ~/synwave.wav --meter
```

Per ascoltare la registrazione, o il multiplex in diretta (Ctrl+C lo ferma), sull'uscita audio della macchina:

```bash
aplay ~/synwave.wav
nc 127.0.0.1 9100 | synwave-tools receiver - --service "<name>" --pcm - | aplay -f S16_LE -r 48000 -c 2
```

4. **In un browser web:** SYNWAVE-TOOLS ha anche un riproduttore. È successivo alla versione 0.0.4: finché nessuna versione pubblicata lo include, eseguilo da una copia del repository. Nulla lo avvia da solo. Elenca i servizi e ne riproduce uno, con testo, immagine e livello; apri `http://127.0.0.1:8081/` sulla macchina e fermalo con Ctrl+C. Ascolta solo sulla macchina stessa: per usarlo da un altro computer aggiungi `--web <indirizzo>:8081` con `--password-file <file>` (la password non è cifratura, quindi solo in una rete fidata).

```bash
git clone --depth 1 https://github.com/JuanenRac/SYNWAVE-TOOLS.git
sudo apt install libfaad2            # once, for DAB+ sound
PYTHONPATH=SYNWAVE-TOOLS/src python3 -m synwave_tools.player tcp://127.0.0.1:9100
```

Questo dimostra che il multiplex è ben formato e porta audio. Non dice nulla del modulatore, di un trasmettitore, della copertura né del comportamento di un vero ricevitore DAB.

## 6. Con lo schermo HMI

Lo schermo fa lo stesso, tranne caricare un logo, impostare un file di ripiego e ascoltare. Non è stato provato su uno schermo reale.

**Prima:**

- Scrivi il firmware dell'ultima versione (file `synwave-hmi-<version>-esp32p4-complete.bin`); questo cancella lo schermo:

```bash
python -m esptool --chip esp32p4 -p <port> -b 460800 write-flash 0x0 synwave-hmi-<version>-esp32p4-complete.bin
```

- Allo schermo serve un token con il ruolo **engineer**, e l'accesso con PIN deve essere spento sul server (di fabbrica): una sessione con PIN può solo vedere il multiplex. Crea il token e aggiungilo all'elenco `tokens`:

```bash
python3 -c 'import secrets,hashlib; t=secrets.token_urlsafe(32); print(t, hashlib.sha256(t.encode()).hexdigest())'
sudoedit /etc/synwave/security.json      # "tokens": {"actor": "screen", "role": "engineer", "token_sha256": "<SHA-256>"}
sudo systemctl restart synwave-server
```

**Sullo schermo:**

1. **Aggiorna:** **Imposta codice tecnico**.
2. **Rete:** scegli l'origine dati **Server di rete**, scrivi l'indirizzo del server `https://<host>:8471` e il token di accesso, e premi **Salva**.
3. Premi **Abbina: leggi il certificato**, confronta l'impronta con quella della macchina e premi **Coincide: fidati**. Per vederla sulla macchina:

```bash
openssl x509 -in /etc/synwave/tls/server.crt -noout -fingerprint -sha256
```

4. **Stazioni**, scheda **Streaming DAB+**.
5. **Salvati** → **Inizia vuoto**. **Nome** rinomina il multiplex.
6. **Aggiungi stazione:** nome e indirizzo; **Prova il flusso**; poi **Salva**. Codifica, bit rate, protezione, lingua, etichette e indirizzo di riserva sono nella stessa finestra.
7. Le frecce cambiano l'ordine; **Salvati** conserva tutto il multiplex; **Ferma uscita** e **Avvia uscita**.

Ogni comando chiede conferma e il codice tecnico.

## 7. Se qualcosa non va

| Sintomo | Cosa controllare |
|---|---|
| Studio non mostra le stazioni in streaming | Il servizio `synwave-stations` deve essere attivo (`journalctl -u synwave-stations`) |
| Una stazione è muta | Il suo indirizzo, quello di riserva e l'allarme nella scheda; un indirizzo locale richiede `private_networks` |
| Manca il pulsante per aggiungere o modificare | Il ruolo deve essere Ingegnere o Amministratore |
| Lo schermo mostra soltanto il multiplex | Token con ruolo engineer, accesso con PIN spento, codice tecnico impostato |
| Multiplex pieno o troppe unità | Abbassa un bit rate o togli una stazione |
| Allarme `CERTIFICATE` | Il certificato dell'indirizzo `https` non è valido: correggi l'indirizzo, oppure disattiva `tls_verify` solo per quella stazione se te ne fidi |

## 8. Prima di usarlo

- Usa solo flussi che hai il permesso di ritrasmettere.
- Far funzionare un trasmettitore richiede una licenza, e gli identificativi reali li assegna la tua autorità.
- Nulla di tutto questo è stato validato su hardware SYNWAVE.
