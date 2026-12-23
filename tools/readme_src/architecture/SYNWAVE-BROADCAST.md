## Input supervision

`src/supervision.rs` decides the health of an input from what the caller reports about each frame (time of arrival, level, damaged or not). An input with no frame for `stale_after_ms` is faulty at once; silent or damaged frames make it faulty after `fail_after_ms`; it is healthy again only after `recover_after_ms` of good frames. Until then it is unknown and does not go on air. The supervisor returns to the primary when it recovers, unless `return_to_primary` is off. An operator may force a source, which is used only while it is healthy, or force silence. The rules are read from a text file, see `docs/examples/supervision.conf`. Time is given by the caller: the module is exercised on a simulated clock and is not connected to the server or to the signal chain.

## Two paths and statistics

`src/link.rs` follows the AF sequence numbers of a source and joins two network paths that carry it. Its tests send packets over simulated paths that lose, repeat, delay and damage them from a fixed seed. See `docs/RUNNING.md`.

## Service

`synwave-broadcastd` connects the supervision to EDI inputs and outputs (`src/service.rs`, `src/transport.rs`, `src/af.rs`). See `docs/RUNNING.md`. The rules in `supervision.rs` themselves read no network.
