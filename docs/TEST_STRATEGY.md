# Test strategy

All functional development follows requirements/design/contracts → failing tests →
observed intended failure → minimum implementation → passing tests → refactor → full
verification → journal and traceability updates. Do not write retrospective tests.

Use GoogleTest/GoogleMock on the host, per-component tests/CMakeLists.txt and target
aliases. Never use sleeps or nondeterministic global RNG state. Independent consumers
exercise component composition. Regressions get behavioral tests.

Future numerical tests include hand-derived examples, forward/loss correctness,
analytical and finite-difference gradients, updates, convergence with bounded steps,
zero/invalid/boundary inputs, overflow/underflow, stability, deterministic seeds and
training/inference consistency. Specify absolute/relative tolerances and why they are
valid for each scalar type and magnitude; do not assert universal cross-toolchain
bitwise equality. Record equation IDs and independent expected-value calculations.

## Bootstrap checks

- Python unittest tests command failure propagation, ordering, cwd independence,
  coverage thresholds and allocation-scanner cross-toolchain behavior.
- GoogleTest verifies a public constrained template and a compiled fixture.
- A separate consumer executable checks link composition and return status.
- GCC Debug, Clang Debug, GCC Release and ASan/UBSan run the host suites.
- MinSizeRel and Cortex-M4 inspect archives for forbidden allocation/runtime symbols.
- clang-format and clang-tidy consume inherited configuration.
- Coverage is >=90% lines/branches when production exists; bootstrap fixtures excluded.

Tooling lives outside the embedded core and may allocate. GoogleTest is never linked
into the embedded consumer. No claim of algorithm coverage is made during bootstrap.
Memory verification includes archives now, ARM linker maps and .su files; future
components need measured object/workspace sizes and bounded call-chain stack budgets.
