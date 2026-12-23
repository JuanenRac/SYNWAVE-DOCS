## External encoder and own encoder

An external encoder that runs as a program of its own, and the first stages of an encoder of our own (which cannot code audio yet), are described in [CODEC_STAGES.md](CODEC_STAGES.md).

## Service

`synwave-encoderd` (`include/synwave/service.hpp`) runs the DAB+ path (super frames with PAD, to a file or as EDI over TCP to the multiplexer) and the FM processor path continuously. See `docs/RUNNING.md`.
