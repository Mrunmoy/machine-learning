# Development journal — infrastructure bootstrap

Date: 2026-11-29. Branch: feat/infrastructure-bootstrap.

## Scope and decisions

The user approved the adoption plan and Nix-first onboarding. The networking repository
at ab52a3420198830c0f68f2d71b3aaf5bf3350fd4 was inspected read-only. Initial README commit
8786031 was pushed to main at the user's explicit request; infrastructure is on a PR branch.
See DESIGN_DECISIONS.md for deviations. No ML algorithms have been implemented.

## Red–Green–Refactor evidence

1. tools/tests/test_dev.py was written first. unittest failed with FileNotFoundError
   for the absent tools/dev.py, establishing the intended missing implementation.
2. Infrastructure consumer/header tests were defined before smoke.cpp. CMake failed
   because smoke.cpp was absent. Adding the minimal compiled fixture enabled tests.
3. Symbol scanner regression tests failed with TypeError for a missing cross-nm
   parameter and AssertionError for an undetected ARM aligned-new symbol. Updated
   scanner accepts the selected tool and rejects that symbol; placement new remains allowed.
4. Nine Python behavioral tests pass. Host Debug bootstrap passes all three CTests.
5. GCC/Clang/Release/sanitizer CTests passed. clang-tidy initially failed to find
   <concepts> because Nix wrappers inject include paths outside compile_commands.json.
   Exporting compiler implicit include paths resolved the error; analysis passed.

## Environment

Pinned tools observed: GCC 13.2.0, Clang/clang-tools 17.0.6, CMake 3.29.2, Ninja 1.11.1,
Python 3.11.10, gcovr 7.2, ARM GCC 12.3.Rel1. Versions derive from flake.lock.
System-only configuration correctly diagnosed missing GoogleTest; Nix bootstrap
supplied it without a separate install. Initial Nix-store access required sandbox approval.

## Outstanding verification and review

Full local verification passed: nine tooling tests, all three CTests in each of four
host profiles, formatting, clang-tidy, MinSizeRel checks and ARM compile/link/scanning.
ARM smoke archive measured 4 bytes text, zero data/bss; this is a fixture, not an ML budget.
Shell syntax and local Markdown links passed. GitHub CI run 46186944787 passed on
commit b5c23544d0b29f3f02260bd6bbee1f485bdc4825 from a clean checkout.

## Review status

- Local inspection: made sanitizer failures fatal through CTest environment settings;
  UBSan's default recovery could otherwise allow a diagnostic with a successful exit.
- Automated review round 1 attempted against b5c23544d0b29f3f02260bd6bbee1f485bdc4825:
  Claude CLI failed with "Credit balance is too low". No review was posted; no completed
  review round is claimed. The configured API authentication took precedence over the
  CLI login. Credentials and account routing were not changed.
- At the initial bootstrap handoff, further rounds were not attempted. This historical
  credit blocker is superseded by the subscription-login resolution below.
- PR #1 remains unmerged pending review. The stricter sanitizer profile passed all three local CTests.
  Final head CI status is available in PR checks and must be green before merge. No algorithm work begins before infrastructure review. Coverage is N/A because production src contains no C++ implementation.
Do not mark this milestone complete until mandatory gates and reviews are resolved.

## Review continuation — 2026-11-29

The authentication failure was an API-key override, not an unavailable subscription.
An existing Claude Max login works when ANTHROPIC_API_KEY/ANTHROPIC_AUTH_TOKEN are omitted
from the child environment. Added explicit --auth subscription (default still preserves
configured authentication), workflow selection and documentation; global credentials unchanged.

Round 1 on 87db973 posted review 6099993469 with ten findings. The inherited reviewer
truncated the diff, so this round is partial and not evidence of full review coverage.
Changes addressing all findings:

- All enabled clang-tidy diagnostics are errors; a real mutable-global fixture failed
  before the fix and now returns nonzero as required.
- Shared sanitizer helper uses -fno-sanitize-recover=all. A standalone invalid-shift
  fixture (without preset environment variables) now fails. Signed overflow was unsuitable
  for this regression because the Nix toolchain defines wrapping behavior through hardening.
- Smoke tests moved into the component's tests/ directory and exercise ml_add_tests.
  Both global-ON/module-OFF and global-OFF/module-ON were observed failing before fixes;
  both now configure, build, and register exactly the expected tests.
- Extended sized/aligned allocation, exception/unwind and RTTI symbol detection;
  all seeded symbols failed detection before the fix and now are rejected.
- Review diffs are batched without dropping files; oversized individual patches fail
  explicitly, tools/MCP are disabled, and PR head changes abort posting stale reviews.
  Batch completeness, oversize rejection and head mismatch tests were red before implementation.
- Scope compiler-wrapper include exports to the Clang analysis preset.
- Correct networking examples and formatter comments; normalize shell printf escapes.

Eighteen tooling tests pass in Nix, including the real compiler/CMake/clang-tidy tests.
Full local verification passed after the fixes: all host profiles, strict analysis,
allocation scans and ARM compile/link checks. Complete follow-up review is next.

## Complete review round 2

Review 6100012797 covered all file batches on b671679. It reported no blocking defects
and fourteen improvement comments; all were addressed before the final round:

- Reject libstdc++ throw helpers and end-catch hooks; expand plain allocation/exception
  and 32-/64-bit placement-new regression cases.
- Footprint parsing fails on missing or corrupt rows instead of reporting false zeros;
  tests cover archive totals, empty output, header-only output and corrupt mixed rows.
  Removed the unsupported -Os label and argv rebinding.
- Validate model-output structure immediately per batch. Malformed entries fail with
  an explicit diagnostic before any review is posted, rather than silently discarding
  potential findings or crashing later with AttributeError.
- Reject unknown module override names. Test all four global/module switch combinations,
  matching-head acceptance and mismatch rejection. External regression tools have a
  60-second timeout and retain failure diagnostics; review subprocesses are also bounded.
- Pin workflow actions to verified upstream commit SHAs. Document that PR #1 uses local
  review because workflow_dispatch is unavailable before its workflow lands on main.
- Mark the original credit-blocker journal entry as superseded.

Red evidence: missing/corrupt footprint outputs falsely passed; unknown module options
configured successfully; throw-helper/end-catch symbols were undetected; model validation
was missing. The new tests failed for each condition before implementation.
Twenty-four tooling tests now pass; the full local verification pipeline passes.
Round 3 will review these fixes; its result and final CI status are recorded in PR #1.

## Final review round 3 and disposition

Review 6100034419 covered de08d70 and supplied 22 functional/robustness/cleanup comments.
All three review rounds are complete. Final-round findings were resolved with targeted
regressions and full local verification; no fourth automated round was started.

- Review budget: at most eight batches, 300 seconds per Claude call, 60 seconds per gh
  call; the workflow allows 60 minutes. An over-budget diff fails explicitly.
- Required coding standard loads relative to the script, not cwd; missing policy fails
  before any review request. Cwd and missing-policy tests were red, then green.
- Hunk-aware diff parsing no longer mistakes +++/--- file content for patch headers.
  Invalid JSON fragments produce a clear diagnostic. Validated model output is consumed
  directly rather than coerced a second time.
- Added hidden-preset filtering, owned-source-only analysis, CLI argument regressions,
  bounded build commands and shared embedded/tool-test helpers. Relative includes are
  checked before invoking the formatter.
- Nix uses Git source filtering for tracked checkouts and a documented path fallback
  for source archives/untracked bootstrap. Doctor checks ARM nm/size as well as host tools.
- Footprint CLI catches parser/process failures without a traceback. External regression
  commands allow five minutes on slower runners and preserve timeout/output diagnostics.
- Expanded nothrow/aligned symbol tests, included smoke public headers in static analysis,
  removed argv rebinding and normalized Python line lengths/spacing.

New regression failures observed before implementation: missing policy loader, corrupted
file/line mapping for header-like content, unbounded review batches, JSON fragment traceback,
hidden-preset acceptance, dependency-source linting, and footprint CLI traceback.
Final local result: 33 tooling tests (all executed in Nix), all host CTests, strict static
analysis, formatting, allocation checks and ARM compile/link passed. CI on the final head
is the last readiness gate and is linked from PR #1. No ML algorithms or hardware support
were added; the reference repository remained read-only. The PR is prepared for merge,
not merged automatically.
