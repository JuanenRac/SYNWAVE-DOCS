## Frame release for a single frequency network

`rtl/synwave_sfn_release.sv` counts samples, notes the sample of each 1PPS and starts a frame on the sample asked for plus the delay of the site. A frame that is late or too far ahead is counted and not taken. A missing, repeated or displaced 1PPS takes the lock away; it holds over for a set time and then latches `cut`, which only a new order clears once locked again. The delay changes only while cut.

In simulation only (`tb/synwave_sfn_release_tb.sv`, two sites with different delays and a 1PPS with jitter from a fixed seed, every figure invented): it is not synthesised or timed, has no registers or pins and is not wired to the transmit guard. It follows no standard of its own; the time stamp that software turns into the target sample is the one of ETSI TS 102 693. Its resolution is one sample; its accuracy would depend on the 1PPS capture, the oscillator and a calibration that do not exist here.
