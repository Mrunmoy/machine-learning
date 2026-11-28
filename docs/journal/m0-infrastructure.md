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
- Rounds 2–3: not attempted because the same account-credit blocker remains.
- PR #1 remains unmerged pending review. The stricter sanitizer profile passed all three local CTests.
  Final head CI status is available in PR checks and must be green before merge. No algorithm work begins before infrastructure review. Coverage is N/A because production src contains no C++ implementation.
Do not mark this milestone complete until mandatory gates and reviews are resolved.
