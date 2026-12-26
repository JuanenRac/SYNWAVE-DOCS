<!-- =============================================================================
SYNWAVE-DOCS
Copyright (C) JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>
GPL-3.0-or-later - see LICENSE
============================================================================= -->

<p align="center">
  <img src="images/SYNWAVE_BANNER.svg" alt="SYNWAVE-DOCS banner" width="100%">
</p>

# SYNWAVE-DOCS

<p align="center">
  <a href="README.md">English</a> |
  <b>Español</b> |
  <a href="README_deu.md">Deutsch</a> |
  <a href="README_fra.md">Français</a> |
  <a href="README_ita.md">Italiano</a> |
  <a href="README_jpn.md">日本語</a> |
  <a href="README_zho.md">简体中文</a> |
  <a href="README_por.md">Português</a>
</p>

**La documentación pública de SYNWAVE y las herramientas que dibujan la marca y escriben los README de todos los repositorios.**

<p align="center">
  <img src="https://img.shields.io/badge/License-GPL%203.0--or--later-D90429.svg" alt="GPL-3.0-or-later">
  <img src="https://img.shields.io/badge/Language-Markdown-5E656E.svg" alt="Language: Markdown">
  <img src="https://img.shields.io/badge/Version-0.0.8-D90429.svg" alt="Version: 0.0.8">
  <img src="https://img.shields.io/badge/Maturity-functional-0B0B0D.svg" alt="Maturity: functional">
</p>

---

**Estado real:** Este repositorio está en una fase inicial. Solo está implementado lo que se indica abajo y nada se ha probado en hardware real de SYNWAVE.

---

## 📋 De un vistazo

| | |
|---|---|
| Versión | `0.0.8` |
| Madurez | Funcional |
| Tecnología | Markdown, Python |
| Destino | Documentación de los repositorios |
| Licencia | GPL-3.0-or-later |
| Pruebas | 7 (`unittest`) |

## 📡 Qué es

La documentación pública de SYNWAVE y las herramientas que dibujan la marca y escriben los README de todos los repositorios.

SYNWAVE es un proyecto de transmisor y excitador digital FM (87-108 MHz) y DAB (174-230 MHz) con salida RF de bajo nivel para amplificadores externos. Son objetivos de diseño, no cifras medidas.

## 🧩 Arquitectura

<p align="center">
  <img src="images/architecture.svg" alt="Arquitectura" width="100%">
</p>

Los generadores mantienen una única fuente para los ocho idiomas, los banners y las figuras. La documentación crece con el diseño y se regenera desde esas fuentes.

### Junto a los programas de la comunidad

La cadena DAB de SYNWAVE se ejecuta junto a ODR-DabMux, ODR-DabMod, etisnoop, dablin, welle.io, dab2eti y eti-cmdline sobre los mismos datos simulados, función por función: [COMMUNITY.md](https://github.com/JuanenRac/SYNWAVE-TEST/blob/main/docs/COMMUNITY.md). La medida se puede repetir porque las versiones están fijadas: los commits de SYNWAVE en [pins.json](https://github.com/JuanenRac/SYNWAVE-TEST/blob/main/tools/community/pins.json), los de etisnoop y ODR-AudioEnc en [setup.sh](https://github.com/JuanenRac/SYNWAVE-TEST/blob/main/tools/community/setup.sh), los de dab2eti y eti-cmdline en [build_others.sh](https://github.com/JuanenRac/SYNWAVE-RF-ANALYZER/blob/main/tests/chain/build_others.sh); el resto de programas de la comunidad son los paquetes de Ubuntu 24.04, listados al final de la página.

La página mide tiempo de procesador, no memoria. La cifra de memoria es de otra prueba, en una Raspberry Pi CM5: con diez emisoras el servicio de emisoras usó cerca de 1,5 GB de memoria y dos de los cuatro núcleos.

## 🔧 Qué hay hoy

Los generadores de README, banners, figuras y ficheros comunes, el banner del ecosistema y el mapa de la familia, una vista de la arquitectura y pruebas de los generadores. Escriben además el manual de usuario y la guía [Crea tu múltiplex](docs/manual/CREATE_MULTIPLEX_spa.md).

## 📊 Estado del proyecto

| Elemento | Estado |
|---|---|
| Estructura, pruebas y CI | 🟡 |
| Funciones | 💡 |
| Validación en hardware real | 🔴 |

🟡 empezado, 💡 previsto, 🔴 sin hacer.

## 📂 Estructura del repositorio

```text
SYNWAVE-DOCS/
├── .github/
│       # Flujos de trabajo y plantillas
├── brand/
│       # Marca del ecosistema
├── docs/
│       # Documentación y fuentes de las figuras
├── images/
│       # Banner, icono y figuras
├── tests/
│       # Pruebas
├── tools/
│       # Herramientas y validador del repositorio
├── README.md, README_deu.md, README_fra.md, README_ita.md
│   README_jpn.md, README_por.md, README_spa.md, README_zho.md
│       # Este documento en ocho idiomas
├── CODE_OF_CONDUCT.md, CONTRIBUTING.md, SECURITY.md
│   SUPPORT.md
│       # Contribución, conducta, seguridad y soporte
├── .gitattributes, .gitignore
│       # Ajustes de Git
├── build-test.bat, build-test.sh, build.bat, build.sh
│   test.bat, test.sh
│       # Lanzadores para compilar, probar y ejecutar
├── CHANGELOG.md
│       # Historial de cambios
├── LICENSE
│       # Texto de la licencia
└── synwave.project.json
        # Manifiesto del proyecto
```

<p align="center">
  <img src="images/repository-structure.svg" alt="Estructura del repositorio" width="100%">
</p>

## 🚀 Primeros pasos

Comprueba el repositorio y después compílalo y pruébalo. Las compilaciones se ejecutan además en GitHub Actions.

```bash
python tools/synwave_ci_validate.py
python -m compileall -q tools tests
python -m unittest discover -s tests -v
```

## 🛡️ Seguridad

Nada transmite por defecto. Armar es distinto de configurar, la inhibición de RF por hardware, independiente, tiene la última palabra y un dato caducado o ausente es desconocido, nunca correcto. Transmitir requiere licencia en la mayoría de países.

## 🔗 Repositorios relacionados

**SYNWAVE** está formado por repositorios independientes. Cada uno tiene su versión, sus pruebas y su README; esta es la familia completa:

* **[SYNWAVE-CORE](https://github.com/JuanenRac/SYNWAVE-CORE)** - El modelo común de SYNWAVE: los contratos y definiciones sobre los que se construyen los demás repositorios.
* **SYNWAVE-DOCS** (este repositorio) - La documentación pública de SYNWAVE y las herramientas que dibujan la marca y escriben los README de todos los repositorios.
* **[SYNWAVE-SERVER](https://github.com/JuanenRac/SYNWAVE-SERVER)** - El servidor de SYNWAVE: el punto único con el que hablan los clientes para la API, el estado y la orquestación.
* **[SYNWAVE-STUDIO](https://github.com/JuanenRac/SYNWAVE-STUDIO)** - La aplicación web para configurar y operar SYNWAVE desde un ordenador.
* **[SYNWAVE-HMI](https://github.com/JuanenRac/SYNWAVE-HMI)** - La consola local del equipo, en una pantalla táctil ESP32-P4.
* **[SYNWAVE-HMI-NETWORK](https://github.com/JuanenRac/SYNWAVE-HMI-NETWORK)** - Un panel independiente para el banco o la pared: una pantalla táctil ESP32-P4 de 10,1 pulgadas que funciona sola y llega al servidor por Ethernet o Wi-Fi.
* **[SYNWAVE-ANDROID](https://github.com/JuanenRac/SYNWAVE-ANDROID)** - La aplicación Android para supervisar y controlar SYNWAVE desde un móvil o una tableta.
* **[SYNWAVE-IOS](https://github.com/JuanenRac/SYNWAVE-IOS)** - La aplicación para iPhone para supervisar y controlar SYNWAVE, adaptación de la de Android.
* **[SYNWAVE-WATCH-ANDROID](https://github.com/JuanenRac/SYNWAVE-WATCH-ANDROID)** - La aplicación Wear OS para alertas y un resumen breve del estado en la muñeca.
* **[SYNWAVE-MEDIA](https://github.com/JuanenRac/SYNWAVE-MEDIA)** - Ingesta de medios: fuentes, búferes, remuestreo y metadatos antes de codificar.
* **[SYNWAVE-ENCODER](https://github.com/JuanenRac/SYNWAVE-ENCODER)** - Los motores de codificación de SYNWAVE, desarrollados por el proyecto.
* **[SYNWAVE-MUX](https://github.com/JuanenRac/SYNWAVE-MUX)** - Multiplexación según cada estándar de difusión, para FM y DAB.
* **[SYNWAVE-BROADCAST](https://github.com/JuanenRac/SYNWAVE-BROADCAST)** - Planificación y coordinación de los servicios en emisión: perfiles, continuidad y conmutación por fallo.
* **[SYNWAVE-CONTROL](https://github.com/JuanenRac/SYNWAVE-CONTROL)** - La frontera entre los servicios y el hardware: abstracción, controladores y supervisión.
* **[SYNWAVE-FPGA](https://github.com/JuanenRac/SYNWAVE-FPGA)** - El diseño de la FPGA: la parte de tiempo real del camino de la señal y sus protecciones en hardware.
* **[SYNWAVE-RF](https://github.com/JuanenRac/SYNWAVE-RF)** - Control de RF: perfiles, permiso para transmitir, datos de calibración y telemetría.
* **[SYNWAVE-RF-ANALYZER](https://github.com/JuanenRac/SYNWAVE-RF-ANALYZER)** - Adquisición y medida sobre una muestra acoplada de la señal de salida.
* **[SYNWAVE-HARDWARE](https://github.com/JuanenRac/SYNWAVE-HARDWARE)** - Los ficheros de diseño de la placa portadora: conversores, relojes, RF de bajo nivel y enclavamiento.
* **[SYNWAVE-PA](https://github.com/JuanenRac/SYNWAVE-PA)** - El diseño de las etapas de potencia FM y DAB por separado, con sus filtros y refrigeración.
* **[SYNWAVE-POWER](https://github.com/JuanenRac/SYNWAVE-POWER)** - El diseño de las fuentes, la distribución en continua, las protecciones y el orden de encendido.
* **[SYNWAVE-FIRMWARE](https://github.com/JuanenRac/SYNWAVE-FIRMWARE)** - El firmware de los controladores de los módulos: etapas de potencia, fuentes y supervisor auxiliar.
* **[SYNWAVE-OS](https://github.com/JuanenRac/SYNWAVE-OS)** - La imagen Linux del módulo de cómputo, con sus servicios, actualización y recuperación.
* **[SYNWAVE-INFRA](https://github.com/JuanenRac/SYNWAVE-INFRA)** - Entrega: empaquetado, firma, listas de componentes, despliegue y vuelta atrás.
* **[SYNWAVE-TOOLS](https://github.com/JuanenRac/SYNWAVE-TOOLS)** - Herramientas de desarrollo: validadores, diagnóstico, análisis de registros y ayudas de laboratorio.
* **[SYNWAVE-TEST](https://github.com/JuanenRac/SYNWAVE-TEST)** - Simuladores, vectores de conformidad y bancos de prueba para todo el ecosistema.
* **[SYNWAVE-SDK](https://github.com/JuanenRac/SYNWAVE-SDK)** - Librerías cliente para programas que usan la API pública de SYNWAVE.
* **[SYNWAVE-UPDATER](https://github.com/JuanenRac/SYNWAVE-UPDATER)** - Busca, instala y actualiza los repositorios de SYNWAVE en un ordenador, un proyecto cada vez, desde la línea de comandos o una ventana en ocho idiomas.

## 👤 Autor

**JuanenRac (Electro Hobby 3D)** · electrohobby3d@gmail.com

## 📄 Licencia

Consulte [LICENSE](LICENSE) (GPL-3.0-or-later).
