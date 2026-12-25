# Crea tu múltiplex

Esta guía crea, paso a paso, un múltiplex DAB+ con emisoras de radio por internet, desde SYNWAVE-STUDIO (un navegador web) o desde la pantalla SYNWAVE-HMI.

**Es software con audio real. No hay salida de radio: no se emite nada.** El resultado es un fichero ETI y un flujo EDI. No se ha probado con un receptor, con un transmisor ni en un módulo de cómputo real (la instalación se ensayó en un contenedor), y la pantalla solo se ha probado en su simulador.

Es un único múltiplex, aparte de las cuatro salidas DAB del servidor (página **Todas las salidas**), que son simuladas.

## 1. Qué necesitas

| Parte | Versión | Qué hace |
|---|---|---|
| SYNWAVE-SERVER | 0.0.8 o posterior | Usuarios y órdenes de Studio y de la pantalla |
| SYNWAVE-STUDIO | 0.0.7 o posterior | El editor en el navegador |
| SYNWAVE-MUX | 0.0.6 o posterior | El servicio de emisoras: toma los streams, los codifica y los multiplexa |
| SYNWAVE-HMI (opcional) | 0.0.6 o posterior | El editor en una pantalla táctil |

- Una Raspberry Pi CM5 con Debian trixie (arm64) y acceso a Internet, con `git`, `python3` y `openssl`.
- Las direcciones de los streams (`http` o `https`) que tengas permiso para usar.

## 2. Instalar

En la máquina, una sola orden instala las últimas versiones publicadas, con el servidor, Studio y el servicio de emisoras:

@@mux_install@@

Termina con `CHECK=PASS` o `CHECK=FAIL`. Después lee el token del primer administrador, abre `https://<host>:8471`, entra con él, crea tu usuario con el rol **Ingeniero** en **Seguridad** y borra el fichero del token:

@@os_token@@

El certificado es autofirmado, así que el navegador avisa hasta que confíes en él. `--lan` abre Studio a tu red; no lo abras nunca a Internet.

El servicio de emisoras arranca con **diez emisoras de ejemplo solo para pruebas de laboratorio**. Su audio y sus logos son de sus emisoras: no los difundas ni los emitas.

## 3. Capacidad

Un múltiplex tiene 864 unidades de capacidad (CU) y el servicio de emisoras admite como máximo 16 emisoras. Con DAB+ y protección 3-A (la de fábrica):

| Tasa binaria (kbit/s) | CU por emisora | Emisoras de esa tasa que caben |
|---|---|---|
| 48 | 36 | 16 |
| 64 | 48 | 16 |
| 80 | 60 | 14 |
| 96 (de fábrica) | 72 | 12 |
| 128 | 96 | 9 |

Un múltiplex que no cabe se rechaza.

## 4. Con Studio

Abre **Emisión** y, si aparecen las dos pestañas, **Emisoras en directo**. Necesitas el rol Ingeniero o Administrador. Los cambios se aplican al momento.

1. **Empieza vacío:** pulsa **Múltiplex nuevo**, después **Empezar vacío** y confirma. Si quieres conservar antes los ejemplos, escribe un nombre y pulsa **Guardar como**.
2. **Ponle nombre:** **Editar el nombre del múltiplex**: nombre (hasta 16 caracteres, sin acentos), nombre corto (8), identificador EId (4 cifras hexadecimales) y código de país ECC (2). `E5F0` y `E2`, los valores que trae, son identificadores de laboratorio de España; un múltiplex real usa los que se le hayan asignado.
3. **Prueba un stream:** **Probar un stream antes de añadirlo** muestra su nivel antes de que entre en el múltiplex.
4. **Añádelo:** **+ Añadir emisora**. Solo hacen falta el nombre y la dirección del streaming; el nombre en el receptor, el corto y el identificador del servicio salen del nombre. También puedes poner una dirección de respaldo, un fichero de reserva, el texto para cuando el stream no envíe título, tipo de programa, idioma, DAB+ o DAB (MPEG Layer II), modo de canales, tasa binaria, protección y logo. Pulsa **Guardar**. Repite con cada emisora.
5. **Compruébala:** cada tarjeta muestra sus vúmetros, el título del stream, la fuente que suena y sus alarmas. **Escuchar aquí** la reproduce en el navegador.
6. **Ordena y ajusta:** las flechas cambian el orden; **Subcanales** muestra lo que ocupa cada servicio.
7. **Guárdalo:** abre **Múltiplex guardados**, escribe un nombre y pulsa **Guardar como**. Un múltiplex guardado es una copia: solo cambia cuando vuelves a guardarlo.
8. **Salidas:** **Salidas ETI y EDI** muestra adónde van y permite añadir destinos EDI por UDP o TCP (apagados hasta que los añadas). **Parar la salida** y **Arrancar la salida** detienen y ponen en marcha el multiplexor.

Cambiar nombres, orden o tasa reinicia el multiplexor y corta la salida unos segundos; Studio pregunta antes. Cada función del editor se puede desactivar en **Funciones**.

Un stream de tu propia red se rechaza hasta que lo permitas:

@@mux_private@@

## 5. Comprobar el resultado

El multiplexor escribe `out.eti` y `out.edi` en `/var/lib/synwave-stations/chain` y sirve ETI en directo en `127.0.0.1:9101` y EDI en `127.0.0.1:9100` (solo desde la propia máquina). El inspector de SYNWAVE-TOOLS lee lo que hay dentro:

@@mux_check@@

## 6. Con la pantalla HMI

La pantalla puede hacer lo mismo, salvo subir un logo, poner un fichero de reserva y escuchar. No se ha probado en una pantalla real.

**Antes:**

- Graba el firmware de la última versión publicada (fichero `synwave-hmi-<version>-esp32p4-complete.bin`); esto borra la pantalla:

@@hmi_flash@@

- La pantalla necesita un token con el rol **engineer**, y el acceso por PIN debe estar apagado en el servidor (así viene): una sesión con PIN solo puede ver el múltiplex. Crea el token y añádelo a la lista `tokens`:

@@mux_screen_token@@

**En la pantalla:**

1. **Actualizar:** **Definir código de técnico**.
2. **Red:** elige el origen de datos **Servidor de red**, escribe la dirección del servidor `https://<host>:8471` y el token de acceso, y pulsa **Guardar**.
3. Pulsa **Emparejar: leer el certificado**, compara la huella con la de la máquina y pulsa **Coincide: confiar**. Para verla en la máquina:

@@fingerprint@@

4. **Emisoras**, pestaña **Streaming DAB+**.
5. **Guardados** → **Empezar vacío**. **Nombre** cambia el nombre del múltiplex.
6. **Añadir emisora:** nombre y dirección; **Probar la dirección**; después **Guardar**. La codificación, la tasa, la protección, el idioma, las etiquetas y la dirección de respaldo están en la misma ventana.
7. Las flechas cambian el orden; **Guardados** conserva el múltiplex entero; **Parar salida** y **Arrancar salida**.

Cada orden pide confirmación y el código de técnico.

## 7. Si algo falla

| Síntoma | Qué mirar |
|---|---|
| Studio no muestra las emisoras de streaming | El servicio `synwave-stations` debe estar en marcha (`journalctl -u synwave-stations`) |
| Una emisora no suena | Su dirección, la de respaldo y la alarma de su tarjeta; una dirección local necesita `private_networks` |
| No hay botón para añadir o cambiar | El rol debe ser Ingeniero o Administrador |
| La pantalla solo muestra el múltiplex | Token con el rol engineer, acceso por PIN apagado, código de técnico definido |
| "El múltiplex está lleno" o sobran unidades | Baja una tasa o quita una emisora |

## 8. Antes de usarlo

- Usa solo streams que tengas permiso para retransmitir.
- Operar un transmisor exige una licencia, y los identificadores reales los asigna tu autoridad.
- Nada de esto se ha validado sobre hardware SYNWAVE.
