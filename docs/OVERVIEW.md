# SYNWAVE overview

SYNWAVE is a digital FM and DAB transmitter and exciter project with a low-level RF output for external power amplifiers. Everything is at skeleton stage.

## Layers

1. **Clients** (SYNWAVE-STUDIO, SYNWAVE-ANDROID, SYNWAVE-WATCH-ANDROID, SYNWAVE-HMI, SYNWAVE-SDK) talk to the server, never to hardware.
2. **SYNWAVE-SERVER** offers HTTP, WebSocket and MQTT and takes its contracts from SYNWAVE-CORE.
3. **Signal and control chain**: SYNWAVE-MEDIA, SYNWAVE-ENCODER, SYNWAVE-MUX, SYNWAVE-BROADCAST, SYNWAVE-CONTROL, SYNWAVE-RF, SYNWAVE-RF-ANALYZER and SYNWAVE-FPGA.
4. **Hardware and firmware**: SYNWAVE-HARDWARE, SYNWAVE-PA, SYNWAVE-POWER and SYNWAVE-FIRMWARE.
5. **Support**: SYNWAVE-OS, SYNWAVE-INFRA, SYNWAVE-TOOLS, SYNWAVE-TEST, SYNWAVE-UPDATER and SYNWAVE-DOCS.

## Ground rules

- Nothing transmits by default. Arming is separate from applying a configuration.
- The independent hardware RF inhibit is the final authority, never software alone.
- A stale or missing value is unknown, never zero and never good.
- A simulation is never presented as a result on hardware.

## Regenerating the repositories

From this repository, with every other SYNWAVE repository cloned next to it:

```text
python tools/sync_ci_tools.py
python tools/make_brand.py
python tools/make_readmes.py
```
