## Channel coding and OFDM model

The OFDM of the air interface is to be generated in the FPGA. `include/synwave/channel_coding.hpp` and `include/synwave/ofdm.hpp` are a reference model of it on a host, to compare that design with (ETSI EN 300 401, transmission mode I): energy dispersal (clause 10), the punctured convolutional code with equal error protection of set A (clause 11), time interleaving (clause 12), the common interleaved frame with its padding (clause 13) and the transmission frame (clause 14): null symbol, phase reference symbol, three symbols of FIC and 72 of MSC, QPSK, frequency interleaving, differential modulation and guard interval. `Modulator::push` takes logical frames of the multiplexer and gives 196 608 complex samples (96 ms at 2.048 MS/s) for every four, with a mean power of one in each symbol.

Limits: no transmitter identification (TII), no time stamps for single-frequency networks, no multiplex reconfiguration (a change of the sub-channels starts the interleaving again), no filtering or crest factor reduction. It is slow and it keeps one bit in a byte. The tests demodulate and decode its own output without noise, and check published values of the standard (the dispersal sequence, puncturing vectors, the size of every protection profile and the frequency interleaver); no receiver or other equipment has read it.

## Multiplex configuration

`include/synwave/multiplex_config.hpp` reads the ensemble, its sub-channels and services from a sectioned text (`docs/examples/multiplex.conf`) and refuses what the FIC cannot carry, naming the line.

## Two paths, statistics and faults

`include/synwave/link_stats.hpp` follows the AF sequence numbers (lost, repeated, late, restarted source). `include/synwave/redundancy.hpp` receives a stream over one or two paths and delivers each packet once and in order; how it is used and what it does not do is in `docs/RUNNING.md`. `include/synwave/fault.hpp` is a simulated path that loses, repeats, delays and damages datagrams from a seed, for the host tests (`tests/test_edi_redundancy.cpp`). All of it runs on a computer.

## Service

`synwave-muxd` (`include/synwave/service.hpp`) runs the multiplexer continuously: inputs by file, TCP, UDP or ZeroMQ (`include/synwave/zmq.hpp`), outputs to files and the network, to several destinations if wanted, time stamps and service information. It is described in `docs/RUNNING.md`.

## Forwarding

`synwave-ediforward` (`include/synwave/edi_forward.hpp`) takes an EDI stream from UDP or TCP and sends the same AF packets on over UDP, with or without PFT, and over TCP. Every output is off until the settings turn it on (see `docs/RUNNING.md`).

## FM engine inputs

The engine can also take its audio from a bank of inputs (`input_bank.hpp`): a primary and a backup RTP stream, each with its own resampler, loop and detectors, an emergency file and a notice in memory. The change of source on a fault is made in the engine. With `--scenario` the two streams come from **simulated** input modules (`sim_input_module.hpp`).
