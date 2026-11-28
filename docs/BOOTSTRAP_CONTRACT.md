# Infrastructure contract

Status: implemented; three review rounds addressed and locally verified, 2026-11-29.
Final head CI must pass before merge.

No ML algorithms are part of this milestone. Build fixtures test infrastructure only.

| ID | Contract | Verification |
|---|---|---|
| INF-001 | Fresh clone uses locked Nix dependencies, without a global GoogleTest installation | Bootstrap and clean CI |
| INF-002 | Debug, Release, sanitizers, GCC, Clang and ARM profiles build | CMake/CI matrix |
| INF-003 | Public consumer builds disable exceptions/RTTI; heap/runtime references fail | Embedded smoke and allocation scanner tests |
| INF-004 | Host-only tests are omitted in cross builds and tests-off builds | CMake profile checks |
| INF-005 | Developer commands propagate failure, reject unknown commands, and work outside repo cwd | Tooling unit tests |
| INF-006 | Format, analysis, coverage, allocation and test failures fail verification | CI commands and tooling tests |
| INF-007 | Coverage excludes fixtures/dependencies and cannot claim an empty core is covered | Coverage policy tests |
| INF-008 | Readmes describe prerequisites, commands, downloads, limitations and recovery | Documentation audit and clean CI |

## Boundaries

Nix supplies pinned tools. CMake owns compilation and test registration. Shell wrappers
enter Nix; a Python command runner orchestrates the same presets used by CI. Library
targets never depend on Nix, Python, GoogleTest, operating systems, or host tools.

Compiled fixtures under tests/smoke exercise target helpers, public headers, template
instantiation, and linking. They contain no library functionality and are not included
in production coverage. Python tests verify tooling behavior before implementation.
