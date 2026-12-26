## Equipment profile

The factory fixes what a unit is for: FM only, DAB only or both, its DAC module (the one for FM or DAB, or the one for both) and its power model. SYNWAVE-SERVER tells every client at `GET /api/v1/equipment`, and each program shows what applies:

| Purpose | Shown | Hidden or disabled |
|---|---|---|
| `FM` | FM transmission, RDS, audio, reference, system | DAB transmission, multiplex, DAB+ streaming, ETI and EDI |
| `DAB` | DAB transmission, multiplex, DAB+ streaming, ETI and EDI, audio, reference, system | FM transmission and RDS |
| `FM_DAB` | everything | nothing |

- Until the factory fixes a profile every function is available, which is what development and tests use.
- Nothing is removed: the programs are the same, and stored settings are kept.
- Fixing the profile is apart from the normal users: a switch of the server, off as shipped, a permission no role holds, a token of the security file, a reason, a confirmation and the RF off.
- The server refuses to enable or arm a channel of an excluded band, to apply a multiplex without DAB and to set the ceiling of the output level above the power model. No figure of a real power model is published; they are set with the profile.

Contract: [CONTRACTS.md](https://github.com/JuanenRac/SYNWAVE-CORE/blob/main/docs/CONTRACTS.md). Routes and configuration: [API.md](https://github.com/JuanenRac/SYNWAVE-SERVER/blob/main/docs/API.md). Simulation only: nothing has run on SYNWAVE hardware.
