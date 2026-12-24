## External encoder and own encoder

An external encoder that runs as a program of its own, and an AAC LC encoder of our own (with HE-AAC as an option that is off by default), are described in `docs/CODEC_STAGES.md`.

## Service

`synwave-encoderd` (`include/synwave/service.hpp`) runs the DAB+ path (super frames with PAD, to a file or as EDI over TCP to the multiplexer) and the FM processor path continuously. See `docs/RUNNING.md`.
