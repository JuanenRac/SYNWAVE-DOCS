# SYNWAVE-DOCS architecture

The public documentation of SYNWAVE and the tools that draw the brand and write the README files of every repository.

The generators keep one source for the eight languages, the banners and the figures. The documentation grows with the design and is regenerated from these sources.

Flow: Sources (tools/readme_src) -> Generators (README, banners) -> Every repository (eight languages).

## Beside the community programs

SYNWAVE's DAB chain is run beside ODR-DabMux, ODR-DabMod, etisnoop, dablin, welle.io, dab2eti and eti-cmdline on the same simulated data, function by function: [COMMUNITY.md](https://github.com/JuanenRac/SYNWAVE-TEST/blob/main/docs/COMMUNITY.md). The run can be repeated because the versions are pinned: the SYNWAVE commits in [pins.json](https://github.com/JuanenRac/SYNWAVE-TEST/blob/main/tools/community/pins.json), the commits of etisnoop and ODR-AudioEnc in [setup.sh](https://github.com/JuanenRac/SYNWAVE-TEST/blob/main/tools/community/setup.sh), those of dab2eti and eti-cmdline in [build_others.sh](https://github.com/JuanenRac/SYNWAVE-RF-ANALYZER/blob/main/tests/chain/build_others.sh); the other community programs are the packages of Ubuntu 24.04, listed at the end of the page.

The page measures processor time, not memory. The memory figure comes from a separate test on a Raspberry Pi CM5: with ten stations the station service used about 1.5 GB of memory and two of the four cores.

## Today

The README, banner, figure and shared-file generators, the ecosystem banner and the family map, an architecture overview and tests of the generators. They also write the user manual and the guide [Create your multiplex](manual/CREATE_MULTIPLEX.md).

![Architecture](../images/architecture.svg)
