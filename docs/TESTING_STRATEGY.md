# How SYNWAVE is tested

| Level | Where | What it shows |
|---|---|---|
| Unit and edge cases | every repository with code (`build-test.sh`, `build-test.bat`) | the logic on a computer |
| Contracts | SYNWAVE-CORE schemas and vectors; SYNWAVE-SERVER, SYNWAVE-SDK and clients check against them | the parts agree on messages and errors |
| Simulators and scenarios | SYNWAVE-TEST | behaviour under injected faults, repeatable from a seed |
| Screens | simulators and browser tests of the clients | what is drawn, not what a real screen shows |
| Hardware | none yet | |

Rules: a fix comes with a regression test; random inputs use a fixed seed; a test that cannot run says it was skipped and why; a simulation is never reported as a result on hardware.
