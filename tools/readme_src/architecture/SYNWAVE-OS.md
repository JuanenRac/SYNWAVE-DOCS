## Installation rehearsal

The workflow `cm5-rehearsal.yml` installs SYNWAVE and NEXUSWAVE together on an arm64 runner of GitHub, inside a Debian trixie container with systemd that keeps Node.js 20 as the system's and holds the ports of other software. It checks signing in, HTTPS from the network, the live channels, a restart and a second run (`tests/cm5_rehearsal/`). Kernel, firmware, storage and network are those of the runner, not of the compute module.
