# Security across SYNWAVE

Each repository says how to report a vulnerability in its `SECURITY.md`.

1. The independent hardware RF inhibit is the final authority; software never is. That circuit has not been built or tried.
2. Nothing transmits by default, and no public route arms the transmitter.
3. Clients talk to the server, never to hardware. The server checks the role of every request.
4. No secret, key or private network address belongs in a repository, an issue, a log or a screenshot.
5. The server listens on its own computer only; from the network it goes behind TLS.
6. Updates are off by default and need an Ed25519 signature checked with a key set on the machine.
7. A missing or old value is unknown, never zero and never good.

Details: SYNWAVE-SERVER `docs/SECURITY_DESIGN.md`, SYNWAVE-INFRA `docs/SECURITY_DESIGN.md`. There has been no external security review.
