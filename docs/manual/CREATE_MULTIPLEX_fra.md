<!-- =============================================================================
SYNWAVE - user documentation
Copyright (C) JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>
GPL-3.0-or-later - see LICENSE
Written by tools/make_manual.py - edit tools/manual_src, not this file.
============================================================================= -->

[English](CREATE_MULTIPLEX.md) | [Español](CREATE_MULTIPLEX_spa.md) | [Deutsch](CREATE_MULTIPLEX_deu.md) | **Français** | [Italiano](CREATE_MULTIPLEX_ita.md) | [日本語](CREATE_MULTIPLEX_jpn.md) | [简体中文](CREATE_MULTIPLEX_zho.md) | [Português](CREATE_MULTIPLEX_por.md)

# Créez votre multiplex

Ce guide crée pas à pas un multiplex DAB+ de stations de radio par internet, avec SYNWAVE-STUDIO (un navigateur web) ou avec l'écran SYNWAVE-HMI.

**C'est un logiciel avec de l'audio réel. Il n'y a pas de sortie radio : rien n'est émis.** Le résultat est un fichier ETI et un flux EDI. Il a été essayé sur un Raspberry Pi CM5 avec dix stations : le fichier ETI a grossi puis a recommencé à 100 MB, et trois stations décodées avec le récepteur logiciel avaient du son. Il n'a été essayé ni avec un récepteur DAB ni avec un émetteur, et l'édition depuis l'écran seulement dans son simulateur.

Il s'agit d'un seul multiplex, distinct des quatre sorties DAB du serveur (page **Toutes les sorties**), qui sont simulées.

## 1. Ce qu'il vous faut

| Partie | Version | Rôle |
|---|---|---|
| SYNWAVE-SERVER | 0.0.8 ou plus récente | Les utilisateurs et les ordres de Studio et de l'écran |
| SYNWAVE-STUDIO | 0.0.7 ou plus récente | L'éditeur dans le navigateur |
| SYNWAVE-MUX | 0.0.7 ou plus récente | Le service des stations : reçoit les flux, les code et les multiplexe |
| SYNWAVE-HMI (facultatif) | 0.0.6 ou plus récente | L'éditeur sur un écran tactile |
| SYNWAVE-TOOLS | 0.0.4 ou plus récente | L'inspecteur de flux et le récepteur logiciel (commande `synwave-tools`), installés par la même commande |

- Un Raspberry Pi CM5 avec Debian trixie (arm64) et un accès à Internet, avec `git`, `python3` et `openssl`.
- Lors de cet essai avec dix stations, le service des stations a utilisé environ deux des quatre cœurs du CM5 et 1,5 GB de mémoire. Plus de stations demandent davantage.
- Les adresses des flux (`http` ou `https`) que vous avez le droit d'utiliser.

## 2. Installer

Sur la machine, une seule commande installe les dernières versions publiées, avec le serveur, Studio et le service des stations :

```bash
d=$(mktemp -d) && git clone -q --depth 1 https://github.com/JuanenRac/SYNWAVE-OS.git "$d" && sudo python3 "$d/tools/update_cm5.py" --lan --apply
```

Elle se termine par `CHECK=PASS` ou `CHECK=FAIL`. Lisez ensuite le jeton du premier administrateur, ouvrez `https://<host>:8471`, connectez-vous avec lui, créez votre utilisateur avec le rôle **Ingénieur** dans **Sécurité** et supprimez le fichier du jeton :

```bash
sudo cat /etc/synwave/first-admin-token
sudo rm /etc/synwave/first-admin-token
```

Le certificat est autosigné : le navigateur avertit tant que vous ne lui faites pas confiance. `--lan` ouvre Studio à votre réseau ; ne l'ouvrez jamais à Internet.

Le service des stations démarre avec **dix stations d'exemple réservées aux essais en laboratoire**. Leur audio et leurs logos appartiennent à leurs diffuseurs : ne les redistribuez pas et ne les émettez pas.

## 3. Capacité

Un multiplex dispose de 864 unités de capacité (CU) et le service accepte au plus 32 stations. En DAB+ avec la protection 3-A (réglage d'origine) :

| Débit (kbit/s) | CU par station | Stations de ce débit qui tiennent |
|---|---|---|
| 32 | 24 | 32 |
| 48 | 36 | 24 |
| 64 | 48 | 18 |
| 80 | 60 | 14 |
| 96 (d'origine) | 72 | 12 |
| 128 | 96 | 9 |

Un multiplex qui ne tient pas est refusé.

## 4. Avec Studio

Ouvrez **Diffusion** et, si les deux onglets apparaissent, **Stations en direct**. Il faut le rôle Ingénieur ou Administrateur. Les modifications s'appliquent aussitôt.

1. **Partir de zéro :** appuyez sur **Nouveau multiplex**, puis **Repartir de zéro** et confirmez. Pour garder d'abord les exemples, saisissez un nom et appuyez sur **Enregistrer sous**.
2. **Le nommer :** **Modifier le nom du multiplex** : nom (16 caractères au plus, sans accents), nom court (8), identifiant EId (4 chiffres hexadécimaux) et code pays ECC (2). `E5F0` et `E2`, les valeurs fournies, sont des identifiants de laboratoire de l'Espagne ; un multiplex réel utilise ceux qui lui sont attribués.
3. **Essayer un flux :** **Tester un flux avant de l'ajouter** montre son niveau avant qu'il entre dans le multiplex.
4. **L'ajouter :** **+ Ajouter une station**. Seuls le nom et l'adresse du flux sont nécessaires ; le nom sur le récepteur, le nom court et l'identifiant du service viennent du nom. Vous pouvez aussi indiquer une adresse de secours, un fichier de repli, le texte affiché quand le flux n'envoie pas de titre, le type de programme, la langue, DAB+ ou DAB (MPEG Layer II), le mode des canaux, le débit, la protection et le logo. Appuyez sur **Enregistrer**. Recommencez pour chaque station.
5. **Vérifier :** chaque carte montre ses vumètres, le titre du flux, la source à l'antenne et ses alarmes. **Écouter ici** la joue dans le navigateur.
6. **Ordonner et régler :** les flèches changent l'ordre ; **Sous-canaux** montre ce que prend chaque service.
7. **Le conserver :** ouvrez **Multiplex enregistrés**, saisissez un nom et appuyez sur **Enregistrer sous**. Un multiplex enregistré est une copie : il ne change que lorsque vous l'enregistrez à nouveau.
8. **Sorties :** **Sorties ETI et EDI** montre où elles vont et ajoute d'autres destinations EDI par UDP ou TCP (désactivées tant que vous ne les ajoutez pas). **Arrêter la sortie** et **Démarrer la sortie** arrêtent et relancent le multiplexeur.

Changer des noms, l'ordre ou un débit redémarre le multiplexeur et coupe la sortie quelques secondes ; Studio demande d'abord. Chaque fonction de l'éditeur peut être désactivée dans **Fonctions**.

Un flux de votre propre réseau est refusé tant que vous ne l'autorisez pas :

```bash
sudoedit /etc/synwave/stations.conf      # private_networks = 192.168.1.0/24
sudo systemctl restart synwave-stations
```

**Sources et codage.** Chaque station prend un flux `http` ou `https` (MP3, AAC ou Ogg, une liste `.pls` ou `.m3u`, ou HLS), puis l'adresse de secours, puis le fichier de secours ; si rien ne sonne, il y a du silence et une alarme. Elle est codée en DAB+ (ou DAB, MPEG Layer II) avec ODR-AudioEnc et ODR-PadEnc, des programmes d'Opendigitalradio installés depuis l'archive Debian, ou avec une commande à vous (`encoder = custom` dans `/etc/synwave/stations.conf`). La sonie est égalisée vers -23 LUFS, avec un interrupteur par station. Le titre du flux sort comme texte dynamique et le logo comme diapositive.

## 5. Vérifier sans récepteur

1. **Dans Studio ou sur l'écran :** chaque station affiche ses niveaux, le titre de son flux et la source en cours, sans alarme. Cela mesure l'audio qui entre dans le codeur, pas ce qui sort du multiplex.

2. **Le flux :** le multiplexeur écrit `out.eti` et `out.edi` dans `/var/lib/synwave-stations/chain` (chacun recommence à 100 MB ; leur lecture demande `sudo`) et sert l'ETI en direct sur `127.0.0.1:9101` et l'EDI sur `127.0.0.1:9100` (depuis la machine seulement). L'inspecteur liste l'ensemble, ses services, les sous-canaux et les erreurs :

```bash
systemctl status synwave-stations
sudo synwave-tools inspector /var/lib/synwave-stations/chain/out.eti
```

3. **Le son :** le récepteur logiciel prend le flux du multiplex, pas un signal reçu par radio, liste ses services et en décode un. Enregistrez 20 secondes d'EDI, listez les services et écrivez-en un dans un fichier WAV. `<name>` est celui qu'affiche `--list` (le nom sur le récepteur, 16 caractères au plus). La coupure au début et à la fin de l'enregistrement peut être signalée comme une erreur EDI.

```bash
sudo apt install netcat-openbsd      # once
timeout 20 nc 127.0.0.1 9100 > ~/synwave.edi
synwave-tools receiver ~/synwave.edi --list
synwave-tools receiver ~/synwave.edi --service "<name>" --wav ~/synwave.wav --meter
```

Pour écouter l'enregistrement, ou le multiplex en direct (Ctrl+C l'arrête), sur la sortie audio de la machine :

```bash
aplay ~/synwave.wav
nc 127.0.0.1 9100 | synwave-tools receiver - --service "<name>" --pcm - | aplay -f S16_LE -r 48000 -c 2
```

4. **Dans un navigateur web :** SYNWAVE-TOOLS a aussi un lecteur. Il est plus récent que la version 0.0.4 : tant qu'aucune version publiée ne le contient, lancez-le depuis une copie du dépôt. Rien ne le lance tout seul. Il liste les services et en joue un, avec son texte, son image et son niveau ; ouvrez `http://127.0.0.1:8081/` sur la machine et arrêtez-le avec Ctrl+C. Il n'écoute que sur la machine : pour l'utiliser depuis un autre ordinateur, ajoutez `--web <adresse>:8081` avec `--password-file <fichier>` (le mot de passe n'est pas un chiffrement, donc seulement sur un réseau de confiance).

```bash
git clone --depth 1 https://github.com/JuanenRac/SYNWAVE-TOOLS.git
sudo apt install libfaad2            # once, for DAB+ sound
PYTHONPATH=SYNWAVE-TOOLS/src python3 -m synwave_tools.player tcp://127.0.0.1:9100
```

Cela montre que le multiplex est bien formé et porte du son. Cela ne dit rien du modulateur, d'un émetteur, de la couverture ni du comportement d'un vrai récepteur DAB.

## 6. Avec l'écran HMI

L'écran fait la même chose, sauf envoyer un logo, définir un fichier de repli et écouter. Il n'a pas été essayé sur un écran réel.

**Avant :**

- Écrivez le micrologiciel de la dernière version (fichier `synwave-hmi-<version>-esp32p4-complete.bin`) ; cela efface l'écran :

```bash
python -m esptool --chip esp32p4 -p <port> -b 460800 write-flash 0x0 synwave-hmi-<version>-esp32p4-complete.bin
```

- L'écran a besoin d'un jeton avec le rôle **engineer**, et la connexion par code PIN doit être désactivée sur le serveur (réglage d'origine) : une session PIN ne peut que regarder le multiplex. Créez le jeton et ajoutez-le à la liste `tokens` :

```bash
python3 -c 'import secrets,hashlib; t=secrets.token_urlsafe(32); print(t, hashlib.sha256(t.encode()).hexdigest())'
sudoedit /etc/synwave/security.json      # "tokens": {"actor": "screen", "role": "engineer", "token_sha256": "<SHA-256>"}
sudo systemctl restart synwave-server
```

**Sur l'écran :**

1. **Mise à jour :** **Définir le code technicien**.
2. **Réseau :** choisissez la source des données **Serveur réseau**, saisissez l'adresse du serveur `https://<host>:8471` et le jeton d'accès, puis **Enregistrer**.
3. Appuyez sur **Associer : lire le certificat**, comparez l'empreinte avec celle de la machine et appuyez sur **Identique : faire confiance**. Pour la voir sur la machine :

```bash
openssl x509 -in /etc/synwave/tls/server.crt -noout -fingerprint -sha256
```

4. **Stations**, onglet **Streaming DAB+**.
5. **Enregistrés** → **Partir de zéro**. **Nom** renomme le multiplex.
6. **Ajouter une station :** nom et adresse ; **Tester le flux** ; puis **Enregistrer**. Le codage, le débit, la protection, la langue, les noms et l'adresse de secours sont dans la même fenêtre.
7. Les flèches changent l'ordre ; **Enregistrés** conserve tout le multiplex ; **Arrêter la sortie** et **Démarrer la sortie**.

Chaque ordre demande une confirmation et le code technicien.

## 7. En cas de problème

| Symptôme | À vérifier |
|---|---|
| Studio ne montre pas les stations en streaming | Le service `synwave-stations` doit tourner (`journalctl -u synwave-stations`) |
| Une station est muette | Son adresse, l'adresse de secours et l'alarme de sa carte ; une adresse locale demande `private_networks` |
| Aucun bouton pour ajouter ou modifier | Le rôle doit être Ingénieur ou Administrateur |
| L'écran ne fait que montrer le multiplex | Jeton avec le rôle engineer, connexion PIN désactivée, code technicien défini |
| Multiplex plein ou trop d'unités | Baissez un débit ou retirez une station |
| Alarme `CERTIFICATE` | Le certificat de l'adresse `https` n'est pas valable : corrigez l'adresse, ou désactivez `tls_verify` pour cette seule station si vous lui faites confiance |

## 8. Avant de l'utiliser

- N'utilisez que des flux que vous avez le droit de rediffuser.
- Exploiter un émetteur demande une licence, et les identifiants réels sont attribués par votre autorité.
- Rien de tout cela n'a été validé sur du matériel SYNWAVE.
