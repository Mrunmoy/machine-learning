# Requirement-to-test traceability

See [bootstrap contracts](BOOTSTRAP_CONTRACT.md) for INF-001 through INF-008.

| Requirement | Evidence / test |
|---|---|
| INF-001 | flake.lock; CI clean checkout → bootstrap.sh |
| INF-002 | dev.sh verify; CMakePresets.json |
| INF-003 | SymbolVerification; ml_no_dynamic_allocation; arm-cortex-m4 |
| INF-004 | host-minsize / arm-cortex-m4 configure and build |
| INF-005 | DeveloperCommands failure, ordering, cwd and invalid-command tests |
| INF-006 | CI verify step; DeveloperCommands.test_build_failure_is_propagated |
| INF-007 | DeveloperCommands coverage gate and empty-production tests |
| INF-008 | README quick start, DEVELOPMENT.md; CI bootstrap step |

Links identify the verification mechanism; execution status is recorded in the journal.
Future algorithm rows include equation ID, contract, implementation and named numerical
oracle test. A file existing is not proof that its verification passed.
