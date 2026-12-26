<!-- =============================================================================
SYNWAVE - user documentation
Copyright (C) JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>
GPL-3.0-or-later - see LICENSE
Written by tools/make_manual.py - edit tools/manual_src, not this file.
============================================================================= -->

[English](USER_MANUAL.md) | **Español** | [Deutsch](USER_MANUAL_deu.md) | [Français](USER_MANUAL_fra.md) | [Italiano](USER_MANUAL_ita.md) | [日本語](USER_MANUAL_jpn.md) | [简体中文](USER_MANUAL_zho.md) | [Português](USER_MANUAL_por.md)

# Manual de usuario e instalación de SYNWAVE

**Nada de SYNWAVE se ha validado sobre hardware.** El servidor trabaja sobre un subsistema simulado, nada emite y ninguna acción descrita aquí inicia una emisión. Este manual describe las últimas versiones publicadas. Para crear paso a paso un múltiplex de radios por internet: [Crea tu múltiplex](CREATE_MULTIPLEX_spa.md).

## 1. Las partes

| Parte | Repositorio | Para qué sirve |
|---|---|---|
| Servidor | SYNWAVE-SERVER | Estado, usuarios, alarmas, programación, RDS, actualizaciones; HTTP, WebSocket y MQTT |
| Studio | SYNWAVE-STUDIO | Manejo y configuración desde un navegador web |
| Aplicación Android | SYNWAVE-ANDROID | Supervisión y control desde un teléfono o tableta |
| Aplicación de reloj | SYNWAVE-WATCH-ANDROID | Estado, alarmas y avisos en un reloj Wear OS |
| Pantalla de pared | SYNWAVE-HMI | Firmware del panel local para una pantalla táctil ESP32-P4 |
| Instalador | SYNWAVE-OS | Instala servidor y Studio en un módulo de cómputo |
| Operación | SYNWAVE-INFRA | Firma de paquetes, comprobación de estado, copia de seguridad |
| Actualizador de fuentes | SYNWAVE-UPDATER | Obtiene y actualiza los repositorios en un ordenador de trabajo |

## 2. Qué necesitas

- Para probarlo en un ordenador: Git y Node.js 22.13 o posterior.
- Para instalarlo: una Raspberry Pi CM5 con Debian trixie (arm64), red durante la instalación, y Python 3 y OpenSSL.
- Aplicación Android: Android 8.0 o posterior. Aplicación de reloj: Wear OS 3 (Android 11) o posterior. Para compilarlas hacen falta el SDK de Android y un JDK.
- Actualizador de fuentes: Python 3.10 o posterior.

## 3. Probarlo en un ordenador

Crea un token y su resumen. Solo se guarda el resumen; conserva el token.

```bash
node -e "const c=require('node:crypto');const t=c.randomBytes(32).toString('base64url');console.log(t, c.createHash('sha256').update(t).digest('hex'))"
```

Escribe fuera del repositorio un fichero de seguridad con ese resumen:

```json
{
  "tokens": [
    { "actor": "maria", "role": "administrator", "token_sha256": "<SHA-256>" }
  ]
}
```

Arranca el servidor (escucha en `http://127.0.0.1:8470`):

```bash
git clone https://github.com/JuanenRac/SYNWAVE-SERVER.git
cd SYNWAVE-SERVER
npm ci
npm run build
SYNWAVE_SECURITY_FILE=/path/outside/the/repository/security.json \
SYNWAVE_DATA_DIR=/path/outside/the/repository/data \
SYNWAVE_ALLOWED_ORIGINS=http://127.0.0.1:5179 npm start
```

En otra terminal, arranca Studio y abre `http://127.0.0.1:5179`:

```bash
git clone https://github.com/JuanenRac/SYNWAVE-STUDIO.git
cd SYNWAVE-STUDIO
npm ci
npm run dev
```

## 4. Instalación en un módulo de cómputo

El instalador se ha ensayado en un contenedor, **no en una máquina real**. Instalar nunca habilita la RF.

Una sola orden instala las últimas versiones publicadas, incluido el servicio de emisoras DAB+:

```bash
d=$(mktemp -d) && git clone -q --depth 1 https://github.com/JuanenRac/SYNWAVE-OS.git "$d" && sudo python3 "$d/tools/update_cm5.py" --lan --apply
```

A mano:

**Paso 1.** En la máquina, con tu usuario:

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

**Paso 2.** Deja en la carpeta `~/packages` los seis ficheros de las versiones del servidor y de Studio: `synwave-server-X.Y.Z.tgz` y `synwave-studio-X.Y.Z.tgz`, cada uno con su `.sha256` y su `.sig`. El instalador rechaza los paquetes sin firma. La clave pública de la firma de las versiones publicadas es `9f82f117a95f161e0aed3801250b510f038ca524f43d83624fc1273050c54bf0`; [cómo comprobar una descarga](https://github.com/JuanenRac/SYNWAVE-SERVER/blob/main/docs/VERIFYING_DOWNLOADS.md). Para firmar paquetes propios, usa tu propia clave y `tools/sign_package.mjs` de SYNWAVE-SERVER.

**Paso 3.** Verifica, lee el plan (segunda orden, no cambia nada) y después instala. `<host>` es el nombre o la dirección que usará el navegador. Quita `--https-bind 0.0.0.0` si a Studio solo se debe llegar desde la propia máquina.

```bash
python3 SYNWAVE-OS/tools/manage_cm5.py verify --packages ~/packages --public-key <public key>
python3 SYNWAVE-OS/tools/install_cm5.py --packages ~/packages --public-host <host> --public-key <public key> \
  --node-archive "$PWD/$file" --node-sha256 "$(grep " $file\$" SHASUMS256.txt | cut -d ' ' -f 1)" --https --https-bind 0.0.0.0
sudo python3 SYNWAVE-OS/tools/install_cm5.py --packages ~/packages --public-host <host> --public-key <public key> \
  --node-archive "$PWD/$file" --node-sha256 "$(grep " $file\$" SHASUMS256.txt | cut -d ' ' -f 1)" --https --https-bind 0.0.0.0 --apply
```

Los programas van a `/opt/synwave`, los ajustes a `/etc/synwave` y los datos a `/var/lib/synwave/data`. El servidor queda en `127.0.0.1:8470`; Studio se sirve por HTTPS en el puerto `8471` con un certificado autofirmado, así que el navegador avisa hasta que confíes en él (o aporta el tuyo con `--tls-cert` y `--tls-key`). El cortafuegos no se toca: si tienes uno, abre tú el puerto 8471.

**Paso 4.** Abre `https://<host>:8471`, entra con el token del primer administrador, crea tus usuarios y borra el fichero del token:

```bash
sudo cat /etc/synwave/first-admin-token
sudo rm /etc/synwave/first-admin-token
```

El teléfono y el reloj pueden comprobar el certificado por su huella:

```bash
openssl x509 -in /etc/synwave/tls/server.crt -noout -fingerprint -sha256
```

## 5. Usuarios y acceso

No hay ningún usuario ni contraseña de fábrica. Un administrador crea los usuarios en el área **Seguridad** de Studio (el servidor necesita una carpeta de datos, que el instalador configura).

| Rol | Leer | Reconocer | Configurar | Pedir silencio RF | Borrar fallos | Cambiar programación | Actualizar |
|---|---|---|---|---|---|---|---|
| viewer | sí | no | no | no | no | no | no |
| operator | sí | sí | no | sí | no | sí | no |
| engineer | sí | sí | sí | sí | no | sí | no |
| service | sí | sí | no | sí | sí | no | sí |
| administrator | sí | sí | no | sí | sí | no | sí |
| auditor | no | no | no | no | no | no | no |

El rol `auditor` solo lee la auditoría. Las contraseñas tienen al menos 10 caracteres. Cada usuario puede activar la verificación en dos pasos (un código de una aplicación autenticadora) en el área Seguridad y recibe diez códigos de recuperación de un solo uso, que se muestran una vez. Guárdalos lejos del teléfono que tiene el autenticador. Un administrador puede restablecer la verificación en dos pasos de otro usuario.

## 6. Uso de Studio

- **Cabecera:** conexión, estado del transmisor, condición de RF, usuario, alarmas críticas y **Pedir silencio RF**.
- **Panel:** estado del transmisor, referencia de tiempo, salud, alarmas activas, telemetría.
- **Todas las salidas:** hasta 8 emisoras FM y 4 múltiplex DAB a la vez, cada uno encendido o apagado tras confirmar. Todo es simulado.
- **Emisión:** el múltiplex de radios por internet ([guía](CREATE_MULTIPLEX_spa.md)) y el fichero de múltiplex de la cadena DAB simulada.
- **FM**, **DAB**, **Amplificador** y alimentación: lecturas, marcadas cuando son simuladas; nivel de salida según la hora (salida simulada).
- **RF:** armar y emitir, solo hacia un supervisor simulado y solo si el servidor lo activa. **Analizador:** lo recibido por el analizador de RF, con niveles relativos.
- **Programación**, **RDS**, **Ajustes**, **Nodos**, **Alarmas**, **Mantenimiento**, **Seguridad** y **Ayuda**. Todavía no se envía nada a un codificador RDS.
- Los **Perfiles** no están implementados; las áreas de validación, sincronismo y red siguen vacías. El tema y el idioma se eligen en la cabecera.

**Pedir silencio RF** solo silencia. La RF se muestra silenciada solo cuando llega la confirmación ("Confirmado por una lectura"); cualquier otra respuesta significa que la RF puede no estar silenciada. Las lecturas que dejan de llegar se muestran como antiguas o desconocidas, nunca como buenas.

"Recordarme en este navegador" mantiene la sesión hasta que salgas; no lo uses en un ordenador compartido.

## 7. Aplicación Android

Descarga `SYNWAVE-ANDROID-<version>.apk` y su `.sha256` de las versiones publicadas de SYNWAVE-ANDROID e instálalo, o compila una versión de prueba e instálala con la depuración USB activada:

```bash
git clone https://github.com/JuanenRac/SYNWAVE-ANDROID.git
cd SYNWAVE-ANDROID
./build.sh            # Windows: build.bat
adb install app/build/outputs/apk/debug/app-debug.apk
```

1. Abre la aplicación y escribe la dirección del servidor con el puerto, por ejemplo `<host>:8471`. Hay dos campos: red del equipo (Ethernet) y Wi-Fi de la pantalla.
2. Con un certificado autofirmado, escribe su huella SHA-256.
3. Entra con usuario y contraseña (y el código de un solo uso), o escribe un token, que solo sirve para leer.

Páginas: **Estado** (con la petición de silencio RF), **Programación**, **Alarmas**, **Ajustes** y **Sistema** (actualizaciones y copia de seguridad para los roles que pueden). Cada orden pide confirmación y ninguna se guarda para enviarla más tarde. "Recordarme" viene desactivado. `http://` sin cifrar solo se admite hacia una dirección de red privada y no va cifrado. La aplicación puede avisar, si se activa, de nuevas alarmas de error y críticas, solo mientras está abierta. Tiene además **Todas las salidas** (8 FM y 4 DAB), espectro, la página de emisoras DAB+, histórico y la página para armar y emitir (simulado).

## 8. Aplicación de reloj

Descarga `SYNWAVE-WATCH-ANDROID-<version>.apk` de sus versiones publicadas, o compílala:

```bash
git clone https://github.com/JuanenRac/SYNWAVE-WATCH-ANDROID.git
cd SYNWAVE-WATCH-ANDROID
./build.sh            # Windows: build.bat
adb install wear/build/outputs/apk/debug/wear-debug.apk
```

El reloj entra con usuario y contraseña, con un token, o toma la sesión del teléfono: en la aplicación del teléfono, **Enviar esta sesión al reloj**. El teléfono necesita tener guardada la huella del certificado, y las dos aplicaciones deben estar firmadas con la misma clave (las publicadas lo están). Antes de entrar muestra la huella del certificado: compárala con la del servidor.

Muestra el estado del transmisor, la petición de silencio y las alarmas activas, puede reconocer alarmas si el rol lo permite y tiene un botón **PARAR** que pide confirmación. No puede armar, emitir ni tocar la configuración o los fallos. Los avisos con la aplicación cerrada son opcionales y comprueban más o menos cada 15 minutos. **No es una alarma de seguridad.**

## 9. Pantalla de pared

En hardware solo se ha probado esto: el firmware grabado por USB en una pantalla se muestra en ella y la pantalla responde. Sus páginas, el tacto, la red, el enlace USB y las actualizaciones **no se han comprobado en una pantalla**. Está compilado para la Guition JC1060P470C (ESP32-P4). Descarga `synwave-hmi-<version>-esp32p4-complete.bin` de las versiones publicadas de SYNWAVE-HMI y grábalo (esto borra la pantalla):

```bash
python -m esptool --chip esp32p4 -p <port> -b 460800 write-flash 0x0 synwave-hmi-<version>-esp32p4-complete.bin
```

En la pantalla elige el idioma en **Ajustes** y, en **Red**, el origen de datos: enlace USB (por defecto, solo estado y silencio) o el servidor de red, con su dirección, el token de un `operator` (`engineer` para cambiar ajustes técnicos y el múltiplex) y el emparejado de su certificado por huella. Fija el código de técnico en la página **Actualizar** durante la instalación. En el lado del ordenador, el enlace USB lo atiende `synwave-hmi-link` de SYNWAVE-HMI o `hmi-bridge` de SYNWAVE-SERVER (desactivado de serie, ver allí `docs/HMI_USB.md`); usa uno de los dos, nunca ambos.

## 10. Actualizaciones

Todo paquete debe llevar una firma válida. Todas las vías automáticas están desactivadas hasta que las actives, y nada se instala sin que una persona lo ordene.

### Desde Studio o la aplicación Android

Activa las actualizaciones una vez en la máquina:

```bash
sudoedit /etc/synwave/update.env          # SYNWAVE_UPDATE_PUBLIC_KEY, SYNWAVE_UPDATE_GITHUB=1, SYNWAVE_UPDATE_UPLOAD=1
sudoedit /etc/synwave/update-agent.env    # SYNWAVE_UPDATE_PUBLIC_KEY, SYNWAVE_AGENT_ENABLED=1
sudo systemctl enable --now synwave-update.path
sudo systemctl restart synwave-server
```

Después, como `service` o `administrator`, en **Mantenimiento**: trae la última versión de GitHub, o sube un paquete y su firma; revisa lo que se muestra e instala ahora (en Studio también a una hora fijada). Cada instalación se confirma dos veces, necesita el transmisor con el silencio confirmado y desarmado, y lo deja silenciado. Si la versión nueva no responde, se vuelve a poner la anterior. También puedes volver a la versión anterior.

### Desde la línea de órdenes

Pon los paquetes firmados más nuevos en `~/packages` y ejecuta otra vez la orden de instalación del apartado 4 (`--node-archive` solo hace falta para cambiar de Node.js). Para volver atrás:

```bash
python3 SYNWAVE-OS/tools/manage_cm5.py rollback
sudo python3 SYNWAVE-OS/tools/manage_cm5.py rollback --apply
```

### Pantalla de pared

En la página de actualización: desde GitHub, o "Receive a package" y envíalo con `tools/send_package.py` de SYNWAVE-HMI. Hace falta el código de técnico. Una imagen que no se mantiene en marcha se deshace en el siguiente reinicio.

### Android y reloj

Las aplicaciones no se actualizan solas: descarga el APK nuevo e instálalo sobre el anterior.

### Fuentes en un ordenador de trabajo

SYNWAVE-UPDATER clona, compila y actualiza un repositorio cada vez. No se actualiza ningún repositorio sin que tú lo elijas.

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

## 11. Copia de seguridad, comprobación y desinstalación

La copia de seguridad de la máquina **no está cifrada** y contiene claves: guárdala con el mismo cuidado que la máquina.

```bash
sudo systemctl stop synwave-server
sudo python3 SYNWAVE-INFRA/scripts/backup_machine.py create /root/synwave-all.tgz --data
sudo systemctl start synwave-server
python3 SYNWAVE-INFRA/scripts/backup_machine.py check /root/synwave-all.tgz
```

Restaurar:

```bash
sudo systemctl stop synwave-server
sudo python3 SYNWAVE-INFRA/scripts/backup_machine.py restore /root/synwave-all.tgz --apply
sudo systemctl restart synwave-server synwave-web
```

El servidor ofrece además su propia copia cifrada en **Mantenimiento** (frase de paso de 12 caracteres o más). Restaurarla exige el transmisor silenciado y desarmado y cierra todas las sesiones.

Comprobación de estado (no cambia nada):

```bash
sudo python3 SYNWAVE-INFRA/scripts/doctor.py --online
```

Quitar los programas; los ajustes y los datos se conservan salvo que añadas `--purge`:

```bash
python3 SYNWAVE-OS/tools/manage_cm5.py uninstall
sudo python3 SYNWAVE-OS/tools/manage_cm5.py uninstall --apply
```

## 12. Seguridad

- Un estado de silenciado o desarmado mostrado por el software no es un dispositivo de seguridad. La inhibición independiente por hardware es la autoridad final.
- Un valor que falta o es antiguo significa desconocido.
- No conectes una antena, un amplificador ni ninguna carga de RF confiando en este software: nada se ha validado sobre hardware.
- Operar un transmisor exige una licencia en tu país.

## 13. Si algo falla

| Síntoma | Qué mirar |
|---|---|
| No puedo entrar | El resumen del token o el usuario; tras 10 intentos fallidos en un minuto, espera un minuto |
| Studio no recibe eventos en directo | `SYNWAVE_ALLOWED_ORIGINS` debe contener la dirección de Studio |
| El servidor no arranca | Un ajuste con un valor que no entiende; lee `sudo journalctl -u synwave-server` |
| El instalador rechaza los paquetes | Falta el `.sha256` o el `.sig`, o la clave pública es otra |
| La aplicación no conecta | Puerto 8471 abierto, dirección con puerto, huella del certificado correcta |
| Actualización rechazada | Lee el motivo: actualizaciones desactivadas, sin clave pública, firma incorrecta o transmisor no silenciado y desarmado |
