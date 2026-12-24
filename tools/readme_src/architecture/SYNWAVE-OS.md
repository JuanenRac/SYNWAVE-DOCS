## Installation rehearsal

The check `cm5-rehearsal`, run on a development machine because it needs the other repositories, installs SYNWAVE and NEXUSWAVE together inside a Debian trixie container with systemd that keeps Node.js 20 as the system's and holds the ports of other software. It checks signing in, HTTPS from the network, the live channels, a restart and a second run (`tests/cm5_rehearsal/`). Kernel, firmware, storage and network are those of the development machine, not of the compute module.

## Certificate and state across upgrades

The certificate is made once and then kept, so that a screen paired with its fingerprint keeps working; `manage_cm5.py fingerprint` shows it. An upgrade copies the state of the server before the new version starts.
