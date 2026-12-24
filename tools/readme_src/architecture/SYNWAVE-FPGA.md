## Frame release for a single frequency network

`rtl/synwave_sfn_release.sv` counts samples, notes the sample of each 1PPS and starts a frame on the sample asked for plus the delay of the site. A frame that is late or too far ahead is counted and not taken. A missing, repeated or displaced 1PPS takes the lock away; it holds over for a set time and then latches `cut`, which only a new order clears once locked again. The delay changes only while cut.

In simulation only (`tb/synwave_sfn_release_tb.sv`, two sites with different delays and a 1PPS with jitter from a fixed seed, every figure invented): it is not synthesised or timed, has no registers or pins and is not wired to the transmit guard. It follows no standard of its own; the time stamp that software turns into the target sample is the one of ETSI TS 102 693. Its resolution is one sample; its accuracy would depend on the 1PPS capture, the oscillator and a calibration that do not exist here.

## Safety latch and host link


Three blocks, in simulation only: not synthesised or timed, without pins, a PCIe endpoint or a memory controller, and not yet joined in one top level.

| Block | What it does |
|---|---|
| `rtl/synwave_safety_latch.sv` | Keeps the fault causes and the first fault in its own clock, reset only by the configuration of the FPGA. Its `safe_ok` output only takes permission away; in the testbench it feeds the interlock input of the transmit guard |
| `rtl/synwave_fault_view.sv` | Read copy of the latched word in the bus clock, rebuilt after a bus reset |
| `rtl/synwave_mailbox.sv` | One-way frame mailbox; two of them make both directions. It does not decode frames |
| `rtl/synwave_dma_reader.sv` | Reads one block of one channel in requests that do not cross 4 KiB, with a time limit and a tag per request |

The control register bank is unchanged: its sticky fault bit is a copy that takes the latched summary as a level, so it comes back after a bus reset, and writing 1 to it does not clear the latch. The clear request of the latch has no register or message yet. What each cause bit means, the offsets, the limits and the times belong to a unit and are parameters; a time limit left at zero faults every read. Testbenches `tb/synwave_safety_latch_tb.sv`, `tb/synwave_mailbox_tb.sv` and `tb/synwave_dma_reader_tb.sv`.

## DAB chain and output blocks

In simulation only, not synthesised or timed and without pins: the DAB chain from the bytes of the sub-channels to I/Q (channel coding, time interleaving, frame assembly, OFDM), the sum of carriers with its ramp and mute, the parallel output of the smaller variant and the JESD204B transport and link layers. The sum and the two outputs are not joined to the chain or to the transmit guard. See [DSP.md](https://github.com/JuanenRac/SYNWAVE-FPGA/blob/main/docs/DSP.md).
