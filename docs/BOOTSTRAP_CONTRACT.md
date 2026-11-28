# Infrastructure contract

The table names verification mechanisms; the
[infrastructure journal](journal/m0-infrastructure.md) records execution results.

| ID | Contract | Verification |
|---|---|---|
| INF-001 | Fresh clone uses locked Nix dependencies, without a global GoogleTest installation | `flake.lock`, bootstrap and clean CI |
| INF-002 | Debug, Release, sanitizers, GCC, Clang and ARM profiles build | `CMakePresets.json`, `dev.sh verify` |
| INF-003 | Public consumer builds disable exceptions/RTTI; heap/runtime references fail | `SymbolVerification`, embedded smoke and `ml_no_dynamic_allocation` |
| INF-004 | Host-only tests are omitted in cross builds and tests-off builds | `host-minsize` and `arm-cortex-m4` builds |
| INF-005 | Developer commands propagate failure, reject unknown commands, and work outside repo cwd | `DeveloperCommands` failure, ordering, cwd and invalid-command tests |
| INF-006 | Format, analysis, coverage, allocation and test failures fail verification | CI verify step and `DeveloperCommands.test_build_failure_is_propagated` |
| INF-007 | Coverage excludes fixtures/dependencies and cannot claim an empty core is covered | `DeveloperCommands` coverage threshold and empty-production tests |
| INF-008 | Readmes describe prerequisites, commands, downloads, limitations and recovery | README quick start, `DEVELOPMENT.md` and CI bootstrap |

## Boundaries

Nix supplies pinned tools. CMake owns compilation and test registration. Shell wrappers
enter Nix; a Python command runner orchestrates the same presets used by CI. Library
targets never depend on Nix, Python, GoogleTest, operating systems, or host tools.

Compiled fixtures under tests/smoke exercise target helpers, public headers, template
instantiation, and linking. They contain no library functionality and are not included
in production coverage. Python tests verify tooling behavior.
