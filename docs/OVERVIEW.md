# SYNWAVE overview

SYNWAVE is a digital FM and DAB transmitter and exciter project with a low-level RF output for external power amplifiers. Most repositories are functional and tested with simulated data; the hardware design repositories are still at the scaffolding stage. On a bench, the screen firmware has been seen running on a display, and the server and Studio run on a Raspberry Pi Compute Module 5 with the radio part simulated. No SYNWAVE radio hardware exists yet.

## Layers

1. **Clients** (SYNWAVE-STUDIO, SYNWAVE-ANDROID, SYNWAVE-WATCH-ANDROID, SYNWAVE-HMI, SYNWAVE-SDK) talk to the server, never to hardware.
2. **SYNWAVE-SERVER** offers HTTP, WebSocket and MQTT and takes its contracts from SYNWAVE-CORE.
3. **Signal and control chain**: SYNWAVE-MEDIA, SYNWAVE-ENCODER, SYNWAVE-MUX, SYNWAVE-BROADCAST, SYNWAVE-CONTROL, SYNWAVE-RF, SYNWAVE-RF-ANALYZER and SYNWAVE-FPGA.
4. **Hardware and firmware**: SYNWAVE-HARDWARE, SYNWAVE-PA, SYNWAVE-POWER and SYNWAVE-FIRMWARE.
5. **Support**: SYNWAVE-OS, SYNWAVE-INFRA, SYNWAVE-TOOLS, SYNWAVE-TEST, SYNWAVE-UPDATER and SYNWAVE-DOCS.

## What is in place in software

- DAB and DAB+: the FIC, the multiplex with ETI and EDI output and the PFT layer with FEC (SYNWAVE-MUX); the audio super frame and the dynamic label with DL Plus (SYNWAVE-ENCODER). SYNWAVE-ENCODER has its own AAC LC encoder, with HE-AAC (SBR) as an option that is off by default, checked with software decoders only; no codec of anyone else is included.
- FM: a multiband audio processor, as a library (SYNWAVE-ENCODER).
- RF mute: a request to mute is told apart from a confirmed mute, which needs three simulated readings that agree (SYNWAVE-CORE, SYNWAVE-SERVER and the clients). Nothing sends the request to a transmitter yet.
- Updates of the server and Studio from GitHub or from a signed package, off by default, and an installer for a compute module with Studio over HTTPS (SYNWAVE-SERVER, SYNWAVE-OS, SYNWAVE-INFRA).
- Themes in SYNWAVE-STUDIO, SYNWAVE-ANDROID and SYNWAVE-HMI.
- The screen of the display (SYNWAVE-HMI), compiled in CI and drawn by a simulator; on hardware it has only been seen that the written firmware is shown and responds.

## FM multiplex: software, not FPGA

In the equipment the FM chain and the multiplex (MPX) run in software (SYNWAVE-MUX and SYNWAVE-ENCODER). The FM/MPX chain in SYNWAVE-FPGA is only a reference bench, in simulation: it is not part of the signal path of the equipment.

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

## User manual

The user and installation manual, in eight languages: [manual/USER_MANUAL.md](manual/USER_MANUAL.md). Nothing in it has been validated on hardware.
