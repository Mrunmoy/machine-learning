# Development journal — infrastructure

2026-11-29: Merged in [PR #1](https://github.com/Mrunmoy/machine-learning/pull/1)
as `a2fc49e`. Added locked Nix tooling, CMake profiles, convenience scripts and
verification gates. [Design decisions](../DESIGN_DECISIONS.md) record the rationale.

## Test-first evidence

| Area | Observed failure before implementation | Result |
|---|---|---|
| Command runner | `FileNotFoundError` for missing `dev.py` | Commands build, test and propagate failures |
| C++ fixture | CMake failed on missing `smoke.cpp` | Public header, compiled library and independent consumer build |
| Symbol scanner | Missing cross-`nm` argument; seeded ARM allocation and runtime symbols went undetected | Selected toolchain and forbidden-symbol regressions pass; placement new remains allowed |
| Analysis | Mutable-global fixture did not fail the gate | Enabled clang-tidy diagnostics are fatal |
| Sanitizers | Failure depended on preset environment | Invalid-shift fixture fails with shared compile flags alone |
| Module switches | Global/module overrides registered incorrect tests; unknown overrides configured successfully | All four switch combinations and unknown-name rejection pass |
| Footprint reporting | Missing/corrupt output reported false zeros or produced a traceback | Parsing and CLI failure regressions pass |
| Review tooling | Missing policy loader, truncated diffs, malformed output and stale-head handling failed regressions | Complete bounded batches, policy loading, output validation and head checks pass |
| Tool selection | Hidden presets accepted; dependency sources included in linting | Only supported presets and owned sources are selected |

Clang analysis initially could not find `<concepts>` because Nix wrapper include
paths were absent from the compilation database. Exporting implicit include paths
for the Clang analysis preset fixed the failure. Signed overflow was unsuitable for
the sanitizer regression because Nix hardening defines wrapping behavior; the test
uses an invalid shift instead.

## Validation

Three review rounds covered heads `87db973`, `b671679` and `de08d70`; the first review
was partial because the original tool truncated the diff. Subsequent rounds used
complete file batches. All 46 findings were addressed.

Final infrastructure head `3d5fb47` passed clean-checkout CI. Local verification
passed 33 tooling tests and three CTests in each of GCC Debug, Clang Debug, GCC
Release and ASan/UBSan, plus formatting, static analysis, allocation scanning,
MinSizeRel and ARM compile/link checks. Production coverage was N/A.

The ARM fixture archive measured 4 bytes of text and zero data/bss. This measures
the fixture only; application storage and stack usage require separate accounting.

## Documentation maintenance — 2026-11-29

[PR #2](https://github.com/Mrunmoy/machine-learning/pull/2) condenses the documentation
and consolidates infrastructure traceability. Review of `9c9b003` identified equation
rendering and policy-preservation issues; fixes retain the original ADR-003 scope
and place work instructions in AGENTS.md. Existing mathematical test requirements
and architecture constraints remain in their respective documents.

Review of `20629ee` confirmed the comment-only code changes and traceability
consolidation. Follow-up edits clarify coverage status, link verification evidence
and align the existing lesson's symbol glossary with its equations. The introductory
lesson originated in `3bf6c17`; its scope is recorded in the [lesson journal](m1-linear-model.md).

Final review of `ab93db4` identified the missing quality-gate preservation rule,
now restored in AGENTS.md, and minor wrapping and notation issues. All three review
rounds and their dispositions are recorded in PR #2.
