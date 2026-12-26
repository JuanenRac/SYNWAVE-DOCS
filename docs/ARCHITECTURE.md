# SYNWAVE-DOCS architecture

The public documentation of SYNWAVE and the tools that draw the brand and write the README files of every repository.

The generators keep one source for the eight languages, the banners and the figures. The documentation grows with the design and is regenerated from these sources.

Flow: Sources (tools/readme_src) -> Generators (README, banners) -> Every repository (eight languages).

## Beside the community programs

SYNWAVE's DAB chain is run beside ODR-DabMux, ODR-DabMod, etisnoop, dablin, welle.io, dab2eti and eti-cmdline on the same simulated data, function by function: [COMMUNITY.md](https://github.com/JuanenRac/SYNWAVE-TEST/blob/main/docs/COMMUNITY.md). The run can be repeated because the versions are pinned: the SYNWAVE commits in [pins.json](https://github.com/JuanenRac/SYNWAVE-TEST/blob/main/tools/community/pins.json), the commits of etisnoop and ODR-AudioEnc in [setup.sh](https://github.com/JuanenRac/SYNWAVE-TEST/blob/main/tools/community/setup.sh), those of dab2eti and eti-cmdline in [build_others.sh](https://github.com/JuanenRac/SYNWAVE-RF-ANALYZER/blob/main/tests/chain/build_others.sh); the other community programs are the packages of Ubuntu 24.04, listed at the end of the page.

The page measures processor time, not memory. The memory figure comes from a separate test on a Raspberry Pi CM5: with ten stations the station service used about 1.5 GB of memory and two of the four cores.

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

## Today

The README, banner, figure and shared-file generators, the ecosystem banner and the family map, an architecture overview and tests of the generators. They also write the user manual and the guide [Create your multiplex](manual/CREATE_MULTIPLEX.md).

![Architecture](../images/architecture.svg)
