# Installing SYNWAVE

Everything here runs with simulated radio data. Nothing transmits and there is no SYNWAVE radio hardware yet; on a bench, only the screen, the server and Studio have been seen on real hardware.

| What | How | Guide |
|---|---|---|
| Server | Node.js 22.13 or newer, `npm ci && npm run build && npm start` | SYNWAVE-SERVER, `docs/INSTALL.md` |
| Studio | `npm ci && npm run dev` on the same computer as the server | SYNWAVE-STUDIO, `docs/USAGE.md` |
| Both on a compute module | installer with signed packages, prints a plan first | SYNWAVE-OS |
| Signing, health check, backup | tools of the delivery repository | SYNWAVE-INFRA |
| Screen of the display | firmware built in CI | SYNWAVE-HMI, `docs/PANEL.md` |
| Scripts and integrations | Python or TypeScript client | SYNWAVE-SDK |
| Work computer with the sources | clone, update and launch | SYNWAVE-UPDATER |

The step by step manual for users, in eight languages, is [manual/USER_MANUAL.md](manual/USER_MANUAL.md). To make a DAB+ multiplex of internet radio stations: [manual/CREATE_MULTIPLEX.md](manual/CREATE_MULTIPLEX.md).

The releases of SYNWAVE-SERVER and SYNWAVE-STUDIO carry a package, its `.sha256` and its `.sig`. The installer and the updates check the signature with a public key set on the machine. That key is published, with the steps to check a download, in SYNWAVE-SERVER [`docs/VERIFYING_DOWNLOADS.md`](https://github.com/JuanenRac/SYNWAVE-SERVER/blob/main/docs/VERIFYING_DOWNLOADS.md).
