<!-- =============================================================================
SYNWAVE - user documentation
Copyright (C) JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>
GPL-3.0-or-later - see LICENSE
Written by tools/make_manual.py - edit tools/manual_src, not this file.
============================================================================= -->

[English](USER_MANUAL.md) | [Español](USER_MANUAL_spa.md) | [Deutsch](USER_MANUAL_deu.md) | **Français** | [Italiano](USER_MANUAL_ita.md) | [日本語](USER_MANUAL_jpn.md) | [简体中文](USER_MANUAL_zho.md) | [Português](USER_MANUAL_por.md)

# Manuel d'utilisation et d'installation de SYNWAVE

**Rien dans SYNWAVE n'a été validé sur du matériel.** Le serveur fonctionne sur un sous-système simulé, rien n'émet et aucune action décrite ici ne lance une émission. Ce manuel décrit les dernières versions publiées. Pour créer pas à pas un multiplex de radios par internet : [Créez votre multiplex](CREATE_MULTIPLEX_fra.md).

## 1. Les éléments

| Élément | Dépôt | Rôle |
|---|---|---|
| Serveur | SYNWAVE-SERVER | État, utilisateurs, alarmes, programmation, RDS, mises à jour ; HTTP, WebSocket et MQTT |
| Studio | SYNWAVE-STUDIO | Exploitation et configuration dans un navigateur web |
| Application Android | SYNWAVE-ANDROID | Supervision et contrôle depuis un téléphone ou une tablette |
| Application montre | SYNWAVE-WATCH-ANDROID | État, alarmes et alertes sur une montre Wear OS |
| Écran mural | SYNWAVE-HMI | Micrologiciel du panneau local pour un écran tactile ESP32-P4 |
| Installateur | SYNWAVE-OS | Installe le serveur et Studio sur un module de calcul |
| Exploitation | SYNWAVE-INFRA | Signature des paquets, contrôle de santé, sauvegarde |
| Mise à jour des sources | SYNWAVE-UPDATER | Récupère et met à jour les dépôts sur un ordinateur de travail |

## 2. Prérequis

- Pour essayer sur un ordinateur : Git et Node.js 22.13 ou plus récent.
- Pour installer : un Raspberry Pi CM5 avec Debian trixie (arm64), un accès réseau pendant l'installation, Python 3 et OpenSSL.
- Application Android : Android 8.0 ou plus récent. Application montre : Wear OS 3 (Android 11) ou plus récent. La compilation demande le SDK Android et un JDK.
- Mise à jour des sources : Python 3.10 ou plus récent.

## 3. Essayer sur un ordinateur

Créez un jeton et son empreinte. Seule l'empreinte est conservée ; gardez le jeton.

```bash
node -e "const c=require('node:crypto');const t=c.randomBytes(32).toString('base64url');console.log(t, c.createHash('sha256').update(t).digest('hex'))"
```

Écrivez hors du dépôt un fichier de sécurité contenant cette empreinte :

```json
{
  "tokens": [
    { "actor": "maria", "role": "administrator", "token_sha256": "<SHA-256>" }
  ]
}
```

Démarrez le serveur (il écoute sur `http://127.0.0.1:8470`) :

```bash
git clone https://github.com/JuanenRac/SYNWAVE-SERVER.git
cd SYNWAVE-SERVER
npm ci
npm run build
SYNWAVE_SECURITY_FILE=/path/outside/the/repository/security.json \
SYNWAVE_DATA_DIR=/path/outside/the/repository/data \
SYNWAVE_ALLOWED_ORIGINS=http://127.0.0.1:5179 npm start
```

Dans un autre terminal, démarrez Studio et ouvrez `http://127.0.0.1:5179` :

```bash
git clone https://github.com/JuanenRac/SYNWAVE-STUDIO.git
cd SYNWAVE-STUDIO
npm ci
npm run dev
```

## 4. Installer sur un module de calcul

L'installateur a été répété dans un conteneur, **pas sur une machine réelle**. L'installation n'active jamais la RF.

Une seule commande installe les dernières versions publiées, service des stations DAB+ compris :

```bash
d=$(mktemp -d) && git clone -q --depth 1 https://github.com/JuanenRac/SYNWAVE-OS.git "$d" && sudo python3 "$d/tools/update_cm5.py" --lan --apply
```

À la main :

**Étape 1.** Sur la machine, avec votre utilisateur :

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

**Étape 2.** Placez dans le dossier `~/packages` les six fichiers des versions du serveur et de Studio : `synwave-server-X.Y.Z.tgz` et `synwave-studio-X.Y.Z.tgz`, chacun avec son `.sha256` et son `.sig`. L'installateur refuse les paquets non signés. La clé publique de la signature des versions publiées est `9f82f117a95f161e0aed3801250b510f038ca524f43d83624fc1273050c54bf0` ; [comment vérifier un téléchargement](https://github.com/JuanenRac/SYNWAVE-SERVER/blob/main/docs/VERIFYING_DOWNLOADS.md). Pour signer vos propres paquets, utilisez votre propre clé et `tools/sign_package.mjs` de SYNWAVE-SERVER.

**Étape 3.** Vérifiez, lisez le plan (deuxième commande, elle ne change rien), puis installez. `<host>` est le nom ou l'adresse qu'utilisera le navigateur. Retirez `--https-bind 0.0.0.0` si Studio ne doit être joint que depuis la machine elle-même.

```bash
python3 SYNWAVE-OS/tools/manage_cm5.py verify --packages ~/packages --public-key <public key>
python3 SYNWAVE-OS/tools/install_cm5.py --packages ~/packages --public-host <host> --public-key <public key> \
  --node-archive "$PWD/$file" --node-sha256 "$(grep " $file\$" SHASUMS256.txt | cut -d ' ' -f 1)" --https --https-bind 0.0.0.0
sudo python3 SYNWAVE-OS/tools/install_cm5.py --packages ~/packages --public-host <host> --public-key <public key> \
  --node-archive "$PWD/$file" --node-sha256 "$(grep " $file\$" SHASUMS256.txt | cut -d ' ' -f 1)" --https --https-bind 0.0.0.0 --apply
```

Les programmes vont dans `/opt/synwave`, les réglages dans `/etc/synwave` et les données dans `/var/lib/synwave/data`. Le serveur reste sur `127.0.0.1:8470` ; Studio est servi en HTTPS sur le port `8471` avec un certificat autosigné : le navigateur avertit jusqu'à ce que vous l'acceptiez (ou fournissez le vôtre avec `--tls-cert` et `--tls-key`). Le pare-feu n'est pas modifié : ouvrez vous-même le port 8471 si vous en avez un.

**Étape 4.** Ouvrez `https://<host>:8471`, connectez-vous avec le jeton du premier administrateur, créez vos utilisateurs et supprimez le fichier du jeton :

```bash
sudo cat /etc/synwave/first-admin-token
sudo rm /etc/synwave/first-admin-token
```

Le téléphone et la montre peuvent vérifier le certificat par son empreinte :

```bash
openssl x509 -in /etc/synwave/tls/server.crt -noout -fingerprint -sha256
```

## 5. Utilisateurs et connexion

Il n'existe aucun utilisateur ni mot de passe par défaut. Un administrateur crée les utilisateurs dans la zone **Sécurité** de Studio (le serveur a besoin d'un dossier de données, que l'installateur configure).

| Rôle | Lire | Acquitter | Configurer | Coupure RF | Effacer les défauts | Modifier la programmation | Mettre à jour |
|---|---|---|---|---|---|---|---|
| viewer | oui | non | non | non | non | non | non |
| operator | oui | oui | non | oui | non | oui | non |
| engineer | oui | oui | oui | oui | non | oui | non |
| service | oui | oui | non | oui | oui | non | oui |
| administrator | oui | oui | non | oui | oui | non | oui |
| auditor | non | non | non | non | non | non | non |

Le rôle `auditor` ne lit que l'audit. Les mots de passe ont au moins 10 caractères. Chaque utilisateur peut activer la vérification en deux étapes (code d'une application d'authentification) dans la zone Sécurité et reçoit dix codes de récupération à usage unique, affichés une seule fois. Conservez-les à l'écart du téléphone portant l'application. Un administrateur peut réinitialiser la vérification d'un autre utilisateur.

## 6. Utiliser Studio

- **En-tête :** connexion, état de l'émetteur, condition RF, utilisateur, alarmes critiques et **Demander la coupure RF**.
- **Tableau de bord :** état de l'émetteur, référence de temps, santé, alarmes actives, télémesure.
- **Toutes les sorties :** jusqu'à 8 stations FM et 4 multiplex DAB à la fois, chacun activé ou coupé après confirmation. Tout est simulé.
- **Diffusion :** le multiplex de radios par internet ([guide](CREATE_MULTIPLEX_fra.md)) et le fichier de multiplex de la chaîne DAB simulée.
- **FM**, **DAB**, **Amplificateur** et alimentation : les mesures, signalées quand elles sont simulées ; le niveau de sortie selon l'heure (sortie simulée).
- **RF :** armement et mise à l'antenne, seulement vers un superviseur simulé et seulement si le serveur l'active. **Analyseur :** ce qu'a reçu l'analyseur RF, avec des niveaux relatifs.
- **Programme**, **RDS**, **Réglages**, nœuds, **Alarmes**, maintenance, **Sécurité** et **Aide**. Rien n'est encore envoyé à un codeur RDS.
- Les profils ne sont pas réalisés ; les zones de validation, de synchronisation et de réseau sont encore vides. Le thème et la langue se choisissent dans l'en-tête.

**Demander la coupure RF** ne fait que couper. La RF n'est affichée coupée que lorsque la confirmation arrive ; toute autre réponse signifie qu'elle n'est peut-être pas coupée. Les mesures qui cessent d'arriver sont affichées comme anciennes ou inconnues, jamais comme bonnes.

"Se souvenir de moi dans ce navigateur" conserve la session jusqu'à la déconnexion ; ne l'utilisez pas sur un ordinateur partagé.

## 7. Application Android

Téléchargez `SYNWAVE-ANDROID-<version>.apk` et son `.sha256` dans les versions publiées de SYNWAVE-ANDROID et installez-le, ou compilez une version d'essai et installez-la avec le débogage USB activé :

```bash
git clone https://github.com/JuanenRac/SYNWAVE-ANDROID.git
cd SYNWAVE-ANDROID
./build.sh            # Windows: build.bat
adb install app/build/outputs/apk/debug/app-debug.apk
```

1. Ouvrez l'application et saisissez l'adresse du serveur avec le port, par exemple `<host>:8471`. Il y a deux champs : réseau de l'équipement (Ethernet) et Wi-Fi de l'écran.
2. Avec un certificat autosigné, saisissez son empreinte SHA-256.
3. Connectez-vous avec un utilisateur et un mot de passe (et le code à usage unique), ou saisissez un jeton, qui ne permet que de lire.

Pages : **État** (avec la demande de coupure RF), **Programme**, **Alarmes**, **Réglages** et **Système** (mises à jour et sauvegarde pour les rôles autorisés). Chaque ordre demande confirmation et aucun n'est gardé pour être envoyé plus tard. "Se souvenir de moi" est désactivé par défaut. Le `http://` non chiffré n'est accepté que vers une adresse de réseau privé. L'application peut, en option, signaler les nouvelles alarmes d'erreur et critiques, seulement tant qu'elle est ouverte. Elle a aussi **Toutes les sorties** (8 FM et 4 DAB), le spectre, la page des stations DAB+, l'historique et la page pour armer et émettre (simulé).

## 8. Application montre

Téléchargez `SYNWAVE-WATCH-ANDROID-<version>.apk` dans ses versions publiées, ou compilez-la :

```bash
git clone https://github.com/JuanenRac/SYNWAVE-WATCH-ANDROID.git
cd SYNWAVE-WATCH-ANDROID
./build.sh            # Windows: build.bat
adb install wear/build/outputs/apk/debug/wear-debug.apk
```

La montre se connecte avec un utilisateur et un mot de passe, avec un jeton, ou reprend la session du téléphone : dans l'application du téléphone, **Envoyer cette session à la montre**. Le téléphone doit avoir enregistré l'empreinte du certificat, et les deux applications doivent être signées avec la même clé (celles publiées le sont). Avant la connexion, elle affiche l'empreinte : comparez-la à celle du serveur.

Elle montre l'état de l'émetteur, la demande de coupure et les alarmes actives, peut acquitter des alarmes si le rôle le permet et a un bouton **ARRÊT** qui demande confirmation. Elle ne peut ni armer, ni émettre, ni toucher à la configuration ou aux défauts. Les alertes application fermée sont facultatives et vérifient environ toutes les 15 minutes. **Ce n'est pas une alarme de sécurité.**

## 9. Écran mural

Seul ceci a été essayé sur du matériel : le micrologiciel écrit sur un écran par USB s'y affiche et l'écran répond. Ses pages, le tactile, le réseau, la liaison USB et les mises à jour **n'ont pas été vérifiés sur un écran**. Il est compilé pour le Guition JC1060P470C (ESP32-P4). Téléchargez `synwave-hmi-<version>-esp32p4-complete.bin` dans les versions publiées de SYNWAVE-HMI et écrivez-le (cela efface l'écran) :

```bash
python -m esptool --chip esp32p4 -p <port> -b 460800 write-flash 0x0 synwave-hmi-<version>-esp32p4-complete.bin
```

Sur l'écran, choisissez la langue dans **Réglages** et, dans **Réseau**, la source des données : liaison USB (par défaut, état et coupure seulement) ou serveur réseau, avec son adresse, le jeton d'un `operator` (`engineer` pour changer les réglages techniques et le multiplex) et l'association de son certificat par empreinte. Définissez le code technicien sur la page **Mise à jour** lors de l'installation. Côté ordinateur, la liaison USB est assurée par `synwave-hmi-link` de SYNWAVE-HMI ou par `hmi-bridge` de SYNWAVE-SERVER (désactivé d'origine, voir `docs/HMI_USB.md` là-bas) ; utilisez l'un des deux, jamais les deux.

## 10. Mises à jour

Tout paquet doit porter une signature valide. Toutes les voies automatiques sont désactivées tant que vous ne les activez pas, et rien n'est installé sans l'ordre d'une personne.

### Depuis Studio ou l'application Android

Activez une fois les mises à jour sur la machine :

```bash
sudoedit /etc/synwave/update.env          # SYNWAVE_UPDATE_PUBLIC_KEY, SYNWAVE_UPDATE_GITHUB=1, SYNWAVE_UPDATE_UPLOAD=1
sudoedit /etc/synwave/update-agent.env    # SYNWAVE_UPDATE_PUBLIC_KEY, SYNWAVE_AGENT_ENABLED=1
sudo systemctl enable --now synwave-update.path
sudo systemctl restart synwave-server
```

Puis, en tant que `service` ou `administrator`, dans **Maintenance** : récupérez la dernière version sur GitHub, ou envoyez un paquet et sa signature ; vérifiez ce qui est affiché et installez maintenant (Studio permet aussi de fixer une heure). Chaque installation est confirmée deux fois, exige un émetteur dont la coupure est confirmée et désarmé, et le laisse coupé. Si la nouvelle version ne répond pas, la précédente est remise. Vous pouvez aussi revenir à la version précédente.

### En ligne de commande

Placez les paquets signés plus récents dans `~/packages` et relancez la commande d'installation de la section 4 (`--node-archive` ne sert qu'à changer Node.js). Pour revenir en arrière :

```bash
python3 SYNWAVE-OS/tools/manage_cm5.py rollback
sudo python3 SYNWAVE-OS/tools/manage_cm5.py rollback --apply
```

### Écran mural

Sur la page de mise à jour : depuis GitHub, ou "Receive a package" puis envoi avec `tools/send_package.py` de SYNWAVE-HMI. Le code technicien est exigé. Une image qui ne tient pas est annulée au redémarrage suivant.

### Android et montre

Les applications ne se mettent pas à jour seules : téléchargez le nouvel APK et installez-le par-dessus l'ancien.

### Sources sur un ordinateur de travail

SYNWAVE-UPDATER clone, compile et met à jour un dépôt à la fois. Aucun dépôt n'est mis à jour sans que vous le choisissiez.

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

## 11. Sauvegarde, contrôle et désinstallation

La sauvegarde de la machine **n'est pas chiffrée** et contient des clés : conservez-la aussi soigneusement que la machine.

```bash
sudo systemctl stop synwave-server
sudo python3 SYNWAVE-INFRA/scripts/backup_machine.py create /root/synwave-all.tgz --data
sudo systemctl start synwave-server
python3 SYNWAVE-INFRA/scripts/backup_machine.py check /root/synwave-all.tgz
```

Restaurer :

```bash
sudo systemctl stop synwave-server
sudo python3 SYNWAVE-INFRA/scripts/backup_machine.py restore /root/synwave-all.tgz --apply
sudo systemctl restart synwave-server synwave-web
```

Le serveur propose aussi sa propre sauvegarde chiffrée dans **Maintenance** (phrase secrète de 12 caractères ou plus). Sa restauration exige un émetteur coupé et désarmé et met fin à toutes les sessions.

Contrôle de santé (ne change rien) :

```bash
sudo python3 SYNWAVE-INFRA/scripts/doctor.py --online
```

Retirer les programmes ; les réglages et les données restent sauf avec `--purge` :

```bash
python3 SYNWAVE-OS/tools/manage_cm5.py uninstall
sudo python3 SYNWAVE-OS/tools/manage_cm5.py uninstall --apply
```

## 12. Sécurité

- Un état coupé ou désarmé affiché par le logiciel n'est pas un dispositif de sécurité. L'inhibition matérielle indépendante a le dernier mot.
- Une valeur absente ou ancienne signifie inconnue.
- Ne branchez ni antenne, ni amplificateur, ni charge RF en vous fiant à ce logiciel : rien n'a été validé sur du matériel.
- Exploiter un émetteur exige une autorisation dans votre pays.

## 13. En cas de problème

| Symptôme | À vérifier |
|---|---|
| Connexion impossible | L'empreinte du jeton ou l'utilisateur ; après 10 essais erronés en une minute, attendez une minute |
| Studio ne reçoit pas d'événements en direct | `SYNWAVE_ALLOWED_ORIGINS` doit contenir l'adresse de Studio |
| Le serveur ne démarre pas | Un réglage à la valeur incomprise ; lisez `sudo journalctl -u synwave-server` |
| L'installateur refuse les paquets | `.sha256` ou `.sig` manquant, ou autre clé publique |
| L'application ne se connecte pas | Port 8471 ouvert, adresse avec port, bonne empreinte |
| Mise à jour refusée | Lisez le motif : désactivée, pas de clé publique, mauvaise signature ou émetteur non coupé et désarmé |
