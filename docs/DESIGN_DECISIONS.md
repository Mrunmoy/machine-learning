# Architecture and engineering adoption decisions

Reference: local network-stack commit `ab52a3420198830c0f68f2d71b3aaf5bf3350fd4`.
The reference remained read-only. Uncommitted networking work was not adopted.
User approved the infrastructure plan and Nix-first onboarding on 2026-11-29.

## ADR-001: Preserve C++20 and embedded restrictions

The reference already uses C++20. Preserve its warning set, no exceptions/RTTI,
static resource ownership, Allman formatting, naming and explicit error propagation.
No C++23 `std::expected`. Error contracts will be designed collaboratively as needed.

## ADR-002: Nix tools, CMake builds

Reuse flake.nix and CMake helper conventions, add a committed lockfile and convenience
scripts. GCC/Clang, GoogleTest, coverage and ARM tools come from one pinned package set.
Nix avoids maintaining a second container environment and simplifies native debugging.
Trade-off: initial Nix installation and downloads. Docker is deferred, not required.
CMake remains usable independently. Minimum CMake is 3.21 for preset schema version 3.

## ADR-003: Intentional domain adaptations

Rename charon/CHARON to ml/ML, omit networking options/utilities and protocol code,
replace RFC traceability with equation/requirement traceability, add lessons. Preserve
MIT notices, journal and ADR conventions. Runtime interfaces are introduced on demand;
no network reactor/PAL is inherited. The copied reference's core dependency diagrams
are not authoritative for this project's dependency direction.

## ADR-004: Close missing verification gates

The reference CI lacks coverage, clang-tidy execution, compiler matrix and cross builds.
Add them without reducing its warnings, formatting, sanitizer or allocation gates.
Coverage policy: >=90% lines and >=90% branches of production C++, excluding tests and
third-party code. Exclusions require documented review. Empty production is N/A, not
100%. Header templates need representative instantiations and requirement traceability.

Reuse the symbol scanner with selectable nm and additional ARM allocation symbols.
It is evidence, not proof: uninstantiated templates and indirect allocation can escape
symbol checks. Review contracts and dependency behavior as well.

## ADR-005: Dependency discovery and CI execution

Use Nix-provided GoogleTest rather than the reference's unpinned system-package-first /
FetchContent fallback. Manual builds must provide its CMake package. This eliminates
hidden network fetches at configure time and makes dependency versions lock-controlled.
Use GitHub-hosted Ubuntu for unprivileged clean CI instead of assuming a charon runner.
Retain manual Claude review on a separately provisioned trusted ml runner.

## ADR-006: Embedded smoke is not a board port

Start with Cortex-M4 soft-float compile/link checks, no vendor SDK, custom runtime or
hardware driver. Use -nostdlib and an explicit entry for the fixture. Preserve symbols
for allocation scanning; retain linker maps and compiler stack-usage output. Actual
board support, hard-float tuning, total application memory and runtime validation are
future milestones. ARM Cortex-M7, RP2040 and ESP32 are not claimed supported yet.

## Review hardening

Review found that inherited naming-only clang-tidy errors did not enforce the documented
analysis gate. All enabled diagnostics are now fatal. Sanitizer failure is encoded in
compile flags as well as preset environment. The Clang include-export workaround is
limited to its analysis preset. Review batching preserves the complete diff; explicit
subscription selection avoids API-key overrides without changing global credentials.
