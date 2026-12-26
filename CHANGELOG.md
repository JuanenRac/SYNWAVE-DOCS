# Changelog

All notable changes to this project are documented here.

## [Unreleased]

- SYNWAVE-HMI-NETWORK, the panel of its own on the network with a 10.1 inch screen, joins the registry and the README sources in eight languages.

- Project manifest: maturity `functional` and evidence `simulator`, shown by the README files and the banner. Tried with automated tests and simulation, not on real hardware.
- The README and banner generators read maturity and evidence from each manifest, with the wording for a repository seen on a bench in eight languages; the overview pages and manuals say what has been seen on real hardware.

## [0.0.8] - Guide to create your multiplex and manual brought up to date

- README sources of SYNWAVE-MUX (eight languages): the FIC and the EDI output in the four transmission modes, and the modulator model through a reconfiguration.

- CodeQL Action 4.39.7 in the shared workflow files.

- README sources of SYNWAVE-FPGA (eight languages): correction of the I/Q modulator, PRBS self-test and the parallel bus of the four ensembles, all in simulation; test count.

- README sources of SYNWAVE-BROADCAST (eight languages): the audio processor, lone sideband stereo and SCA of the simulated multiplex, and its number of tests.
- README sources of SYNWAVE-SERVER (eight languages): the single programme grid, off as shipped.
- Architecture page: the equipment profile the factory fixes (FM, DAB or both, and the power model) and what each program shows with it.
- README sources of SYNWAVE-ENCODER and SYNWAVE-MUX (eight languages): switches and band AGC of the FM audio processor, and the processor as an option of the FM signal engine.
- Shared files: package builds for SYNWAVE-BROADCAST and SYNWAVE-CONTROL (ARM64 programs, to be signed like the other parts).
- README sources and manual (eight languages): four DAB ensembles of the FPGA, the screen of the equipment and its USB link, the equipment profile, the new pages of the Android app and what has been seen on a display.

### Changed

- The package builds of SYNWAVE-MUX, SYNWAVE-ENCODER and SYNWAVE-TOOLS are made for arm64 and amd64 and put together into one list of checksums.

## [0.0.7] - Guide to create your multiplex and manual brought up to date

- README sources of SYNWAVE-ANDROID (eight languages): RDS, level timetable, EDI reception, level meters, server search, encoder and language of each station, server settings and the new pages.
- README sources of SYNWAVE-HMI (eight languages): the paragraph about the no-data reasons, meters, RDS profiles and EDI reception back in the shared source, encoder and language of each station, preflight, and the emergency warning page that does not work end to end yet.
- README sources of SYNWAVE-MUX and SYNWAVE-SERVER (eight languages): the project's own loudness leveller, ETI and EDI files off as shipped, server settings from a client and backups that keep them.
- README sources of SYNWAVE-ENCODER (eight languages): GStreamer, VLC and JACK inputs.
- README sources of SYNWAVE-CONTROL (eight languages): CAN host, I2C rules, messages between two units and the supervisor against the simulated FPGA.
- README sources of SYNWAVE-RF-ANALYZER and SYNWAVE-OS (eight languages): measurement campaigns and the ITU mask of FM; update agent installed ready, restart and analyzer switch from Studio.
- README sources: test counts of fourteen repositories as the CI of main runs them.
- Shared files: the CodeQL action of the common workflow is the version already merged in most repositories.
- README sources of SYNWAVE-BROADCAST (eight languages): the FM program with its emergency warning, and the test count.
- README sources of SYNWAVE-FPGA (eight languages): the emission gate and the joined design as they are now, and the message engine, off from the factory.
- README sources: captions of the new screenshots of SYNWAVE-STUDIO, SYNWAVE-HMI and SYNWAVE-ANDROID in eight languages.

- Guide "Create your multiplex" (eight languages): sources and coding of each station, and the player of SYNWAVE-TOOLS in a web browser.
- README sources of SYNWAVE-DOCS and SYNWAVE-TEST (eight languages): the comparison with the community programs, their pinned versions and the memory seen with ten stations.
- README sources of SYNWAVE-FPGA, SYNWAVE-SERVER, SYNWAVE-TOOLS and SYNWAVE-RF-ANALYZER (eight languages): emission gate in simulation, discovery on the local network on from the factory, the player, the calibration through the server, and the test counts.
- Guide "Create your multiplex" (eight languages): how to check the multiplex without a receiver, with the stream inspector and the software receiver, what was seen on a Raspberry Pi CM5 with ten stations and what it used, up to 32 stations, and the certificate alarm.
- README sources of SYNWAVE-RF-ANALYZER (eight languages): the calibration of levels and frequency against a reference of the user, off as it comes.

## [0.0.6] - Guide to create your multiplex and manual brought up to date

- CI: the CodeQL actions are updated to their current revision.
- New guide "Create your multiplex" in eight languages (`docs/manual/CREATE_MULTIPLEX*.md`): a DAB+ multiplex of internet radio stations step by step, from SYNWAVE-STUDIO and from the SYNWAVE-HMI screen, with the published versions and with what is simulated or untried said. `tools/make_manual.py` writes it and a test checks it.
- User manual (eight languages) brought up to date with the published releases: one command install, what each role may do, the areas of Studio and the 8 FM and 4 DAB outputs, the released Android and watch packages, the stop button of the watch, the certificate pairing of the screen and its firmware download.
- README sources (eight languages): the 8 FM and 4 DAB outputs, simulated, in SERVER, STUDIO, HMI and ANDROID, and the link to the guide in SYNWAVE-DOCS.

## [0.0.5] - README sources brought up to date with the whole ecosystem

- README sources (eight languages): single frequency network timing and the other new parts of the DAB modulator, real audio in the chain service, transmitter identification and the limits of the RF analyzer, DAB network settings from the screen and the phone, and the test counts.
- Links to a file of `docs/` in a generated architecture page now work from inside that folder.
- README sources (eight languages) and architecture pages brought up to date with what is merged: the RDS editor, the output level timetable, the multiplex editor, changes from the screen and the latest functions of the other repositories, with the current numbers of tests; text written by hand in the README files and pages of RF, MEDIA, FPGA and the screenshot notes is now in the sources. SYNWAVE-IOS, on hold, keeps its CI files.
- README sources of SYNWAVE-SDK: the RDS data sources and level timetable, the streaming stations, the licensed level limit and the number of tests (224).
- README sources of SYNWAVE-MUX: ZeroMQ encoder inputs, further EDI destinations, live changes and the streaming stations.
- README generator: a local folder that is not part of a repository no longer stops it.

- CI: a push starts the workflows only on `main`, so a pull request is no longer checked twice. The common workflows written for the family follow the same rule.
- README sources of SYNWAVE-TOOLS (eight languages): the stream converter and EDI finder, and its number of automated tests (112).
- README sources of SYNWAVE-MUX (eight languages): packet components and service linking are signalled (the packets themselves are not made), and its number of automated tests (36).
- README sources of SYNWAVE-ENCODER (eight languages): its own encoder, the sound card and AES67 inputs, drift compensation, EDI over TCP and UDP, labels and slideshow, and its number of automated tests (34).
- SYNWAVE-TOOLS README sources (eight languages): the software receiver and its number of automated tests (95).
- README sources of SYNWAVE-TOOLS: the DAB stream inspector and the number of automated tests (83).
- SYNWAVE-ANDROID and SYNWAVE-IOS sources: the stop button inside the confirmation dialogs, and their number of automated tests (89 and 58).
- README and architecture sources of SYNWAVE-ENCODER: its own AAC LC encoder for DAB+ (no HE-AAC yet, patent note) and its number of automated tests (32).
- SYNWAVE-HMI README sources (eight languages): arming from the screen with a PIN, the idle lock, acknowledging and clearing, history, RF analyzer and programme notices, with their pictures.
- README sources: SYNWAVE-STUDIO applies its DAB multiplex to the simulated DAB chain service; the numbers of automated tests of SYNWAVE-SERVER and SYNWAVE-STUDIO.
- The CI workflow of SYNWAVE-RF-ANALYZER installs NumPy; README sources and test counts of RF-ANALYZER and BROADCAST (sender address filter).
- SYNWAVE-ANDROID and SYNWAVE-IOS architecture sources: where the stop button stays while the station is armed or on air, and the number of automated tests of SYNWAVE-IOS (57).
- Number of automated tests of SYNWAVE-SDK brought up to date (209).
- README sources: number of tests of SYNWAVE-ANDROID, SYNWAVE-FPGA and SYNWAVE-WATCH-ANDROID added, and those of SYNWAVE-CONTROL, SYNWAVE-CORE and SYNWAVE-SERVER brought up to date.
- README and architecture sources: SYNWAVE-WATCH-ANDROID can stop the transmission; the architecture page of SYNWAVE-FPGA matches its repository again.
- SYNWAVE-IOS README source (eight languages): the broadcast page with its two confirmed orders and its stop button, its architecture section and its number of automated tests.
- README sources (eight languages): the audio inputs and stream titles of SYNWAVE-ENCODER, and its number of automated tests (31).
- README sources (eight languages): the live spectrum of SYNWAVE-STUDIO with its picture, the DAB demodulator and new functions of SYNWAVE-RF-ANALYZER, and the current test counts.
- README sources of SYNWAVE-ENCODER (eight languages): what has been read back by software receivers, the EBU Latin label and the encoder as a plug-in.

## [0.0.4] - Sources of the README files and user manual brought up to date

- Numbers of automated tests of SYNWAVE-SERVER (374) and SYNWAVE-STUDIO (376) brought up to date.
- Numbers of automated tests of SYNWAVE-CONTROL (22) and SYNWAVE-TEST (326) brought up to date.
- README sources (eight languages): the network inputs, RTP output and multiplex power meter of SYNWAVE-MEDIA, the multicast EDI sources of SYNWAVE-BROADCAST, the FPGA driver of SYNWAVE-OS (simulated device only) and the audio reader of SYNWAVE-TOOLS.
- Node.js 22.13 or newer, which SYNWAVE-SERVER needs, in the README sources, the user manual (eight languages) and `docs/INSTALLATION.md`.
- Numbers of automated tests of SYNWAVE-BROADCAST, CONTROL, MEDIA, MUX, POWER, SERVER and TOOLS brought up to date.
- Number of automated tests of SYNWAVE-OS brought up to date (80).
- SYNWAVE-STUDIO README source (eight languages): the RF analyzer and notice channels, the emission screen, the FM, DAB and Settings areas with their three pictures and the number of automated tests, so that regenerating keeps them; the Android architecture page names the stop order of the broadcast page.
- Shared files: the `.gitignore` lines of SYNWAVE-STUDIO (`test-results/`) and SYNWAVE-HMI (`dependencies.lock`) are written by the master.
- CI of SYNWAVE-MEDIA: libsrt, ffmpeg and an Icecast server are installed for the network inputs and their interoperability tests.
- SYNWAVE-ANDROID README source (eight languages): the broadcast page with its two confirmed orders and its stop button, in place of saying that no order starts a transmission.
- Readme sources: the DAB chain and converter blocks of SYNWAVE-FPGA, the label and slideshow of `synwave-dabframes`, and the test counts of ENCODER and FIRMWARE.
- Numbers of automated tests of SYNWAVE-CONTROL and SYNWAVE-SERVER brought up to date.
- SYNWAVE-HMI README (eight languages): the screen pictures and their captions, with the FM, DAB, amplifier and equipment settings pages in place of the former audio and RDS pages.
- README sources brought up to date with main: the numbers of automated tests (and a row for SYNWAVE-SERVER), "What is here today" of the SDK, server, multiplexer, FPGA, encoder, RF analyzer and tools in the eight languages, and the architecture pages of the Android app, FPGA, multiplexer, system image and RF analyzer.

- SYNWAVE-MUX README (eight languages): the FM signal engine against a simulated FPGA and the number of automated tests.
- SYNWAVE-STUDIO README (eight languages): pictures of the multiplex editor and of the PA and power panels, what they do and the number of automated tests.
- The project manifest and the texts of the README files (eight languages) describe what the repository does today in place of calling it a skeleton.
- README generator: the quick facts of each repository give the number of automated tests, from `tools/readme_src/tests.py`.
- README (eight languages): the quick facts give the number of automated tests.

## [0.0.3] - Family documentation and screenshots

- SYNWAVE-IOS, the iPhone application, in the list of repositories, with its README words in eight languages, its workflows on macOS (tests, build for the simulator and a manual unsigned build) and its launchers.
- The public key of the release signatures is given in the user manual (eight languages) and `docs/INSTALLATION.md`, with a link to the steps to check a download.
- `docs/OVERVIEW.md` says that FM/MPX runs in software in the equipment and that the chain in SYNWAVE-FPGA is only a reference bench.
- User and installation manual in eight languages (`docs/manual`), written by `tools/make_manual.py` from `tools/manual_src`: server, Studio, Android and watch apps, wall screen, installation on a compute module, updates, backup and safety limits. Nothing in it has been validated on hardware.
- `docs/INSTALLATION.md` links the manual and no longer says that no signed release exists.
- README sources, in eight languages: how to check a download (SYNWAVE-SERVER, SYNWAVE-STUDIO) and that the FM/MPX chain of SYNWAVE-FPGA is only a reference bench, FM/MPX running in software in the equipment.

- README sources: the FM multiplex chain and the DAB mode I OFDM modulator of SYNWAVE-FPGA, both in simulation only.

### Changed

- README sources, in eight languages, brought up to date with what is in the main branches: the programme timetable, the protections and the time reference rules, the simulated equipment, the screen pages, the watch and phone applications, the services of the signal chain, and the features row of the status table.
- `docs/ARCHITECTURE.md` of each repository can carry further English sections from `tools/readme_src/architecture/`, so that regenerating does not remove them.
- The shared workflow and launchers of SYNWAVE-FPGA also build and run the testbenches of the mute check and of the control register bank.
- `sync_ci_tools.py`: the consumers of SYNWAVE-SERVER are tested in CI against its current `main` (Studio, SDK and TEST), no longer a fixed commit.
- The SYNWAVE-SERVER commit that SYNWAVE-STUDIO is checked against is moved to the one with persistence and users.

### Added

- Common documentation of installation, security and testing (`docs/INSTALLATION.md`, `docs/SECURITY_OVERVIEW.md`, `docs/TESTING_STRATEGY.md`).
- Screenshot entries for the SYNWAVE-HMI screens and for the new pages of SYNWAVE-STUDIO, in eight languages.
- The README files can carry a screenshots section (`tools/readme_src/shots.py`), in eight languages; a listed image that is missing stops the generator. SYNWAVE-STUDIO is the first with screenshots.
- README sources, in eight languages, for what is already in the main branches: DAB and DAB+ (FIC, audio super frame, dynamic label, multiplex with ETI and EDI output, PFT with FEC), the multiband FM processor, the themes of Studio and Android, program updates (off by default), the installer for a compute module with HTTPS, the signing of packages, the state of a request to mute RF, users and backups, the client address behind the web proxy and the screen and USB link of the display; the overview lists what is in place.
- Screenshot entries for SYNWAVE-ANDROID, SYNWAVE-SDK, SYNWAVE-SERVER, SYNWAVE-TEST, SYNWAVE-TOOLS, SYNWAVE-UPDATER and SYNWAVE-WATCH-ANDROID.

## [0.0.2] - First release

### Added

- `sync_ci_tools.py` writes a manual package build workflow into the repositories that produce an installable file.
- `make_readmes.py --repo NAME` writes or checks one repository only (repeat it for several), and a failed check says how many files are stale.
- Test of the `--repo` option and of the architecture text of every repository.
- `make_readmes.py` leaves local tool caches (`.pytest_cache`, `.ruff_cache`, `.mypy_cache`, `.venv`) out of the repository tree instead of stopping on them.
- README sources, in eight languages: what SYNWAVE-PA (protection model for standing-wave ratio and temperature), SYNWAVE-POWER (power-up order and rail limits model) and SYNWAVE-RF (level and gain along an RF chain) hold today.
- README sources, in eight languages: what SYNWAVE-RF-ANALYZER holds today (the measurement model in Python and C++ with parity, declared uncertainties and the seeded synthetic generator) and what SYNWAVE-TEST holds today (the simulated transmitter bench with eight fault scenarios and its safety checker).
- README sources, in eight languages: what SYNWAVE-STUDIO (status panel, permanent header and contract test), SYNWAVE-CORE (OpenAPI and AsyncAPI contracts) and SYNWAVE-SERVER (`/me` and contract tests) hold today.
- README sources: what SYNWAVE-MEDIA, SYNWAVE-ENCODER and SYNWAVE-MUX hold today (the resampler, the audio input with pre-emphasis and the DAB+ data model, the FM composite and the RDS generator), in eight languages, and their features marked as started in the status table.
- README sources: a repository can now carry extra titled sections (`sections`) after its architecture text; SYNWAVE-ENCODER and SYNWAVE-MUX use them for the scope of the first laboratory step and, in MUX, the composite model. They are written to the README in eight languages and to `docs/ARCHITECTURE.md` in English.
- README sources, in eight languages: the pluggable codec interface of SYNWAVE-ENCODER, the EDI input of SYNWAVE-MUX and the host twin and supervisor of SYNWAVE-CONTROL are now extra sections, so regenerating the README files and `docs/ARCHITECTURE.md` keeps them; the "today" text of ENCODER and MUX names the codec interface and the EDI reader.
- README sources: what SYNWAVE-HMI holds today now includes the front-panel LED control, in eight languages.
- SYNWAVE-UPDATER in the registry, the generated README files, the family map and the overview.
- README sources: what SYNWAVE-CORE holds today, in eight languages.
- README sources: what SYNWAVE-SERVER holds today, in eight languages, and its features marked as started in the status table.
- README sources: what SYNWAVE-STUDIO holds today, in eight languages, and its features marked as started.
- Workflow of SYNWAVE-STUDIO: a job that tests it against a pinned SYNWAVE-SERVER with its simulated subsystem.
- README sources: SYNWAVE-STUDIO offers only what the role may do, clears latched faults and asks to mute RF, in eight languages.
- README sources: what SYNWAVE-SDK holds today (token, readings, orders to mute RF, acknowledge and clear a fault, errors with their code), in eight languages.
- Workflow of SYNWAVE-STUDIO: the pinned SYNWAVE-SERVER is now one that says who a token belongs to (`GET /api/v1/me`).

### Changed

- README sources: what SYNWAVE-ANDROID has today (server address over two paths and connection state).
- README sources: what SYNWAVE-CONTROL holds today now covers the host twin of the transmitter with its supervisor, the strict configuration, the deterministic scenarios and the mute on request, and what SYNWAVE-TEST holds today now covers the transmitter model, the contract (version 1), the reference controller, the integration scenarios, the bench and the command line, in eight languages.
- README sources: what SYNWAVE-SDK holds today now names the configuration transactions and the follower of the WebSocket of events that reconnects without losing events, in eight languages, so the source agrees with its architecture document.
- The name and e-mail of the author are now in the file headers and in an author section of the README in the eight languages.
- The workflows use the newer pinned versions of the actions they call.

### Fixed

- README sources, in eight languages, no longer call open what is already fixed: the inputs of the first version (SYNWAVE-MEDIA), no DAB+ codec in the equipment and the FM multiband processor still to be written (SYNWAVE-ENCODER), the split with the FPGA (SYNWAVE-MUX), the CAN bus of the module controllers (SYNWAVE-FIRMWARE) and Debian as the base system (SYNWAVE-OS). The repositories themselves pick the texts up when their documents are regenerated.

- README sources of SYNWAVE-UPDATER, in eight languages: they no longer say that no release key is configured; the public key is shipped and pinned.

## [0.0.1]

- Repository skeleton: Generators of the README files, banners, figures and shared repository files; architecture overview; tests.
