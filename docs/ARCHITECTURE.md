# SYNWAVE-DOCS architecture

The public documentation of SYNWAVE and the tools that draw the brand and write the README files of every repository.

The generators keep one source for the eight languages, the banners and the figures. The documentation grows with the design and is regenerated from these sources.

Flow: Sources (tools/readme_src) -> Generators (README, banners) -> Every repository (eight languages).

## Today

The README, banner, figure and shared-file generators, the ecosystem banner and the family map, an architecture overview and tests of the generators. They also write the user manual and the guide [Create your multiplex](manual/CREATE_MULTIPLEX.md).

![Architecture](../images/architecture.svg)
