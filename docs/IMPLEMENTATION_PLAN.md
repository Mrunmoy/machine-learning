# Implementation plan

1. Adopt standards, architecture boundaries, contracts and documentation.
2. Establish pinned setup, CMake helpers/profiles and infrastructure fixtures.
3. Verify formatting, analysis, host matrices, sanitizers, coverage policy and ARM smoke.
4. Open the bootstrap PR, run CI, record review rounds and resolve findings.
5. Begin the first collaborative mathematical lesson only after infrastructure review.

No algorithm implementation is authorized as part of bootstrap. For each later lesson:
problem → model → derivation of each operation → worked example → C++ contracts → TDD
→ collaborative implementation → correctness/resource verification → permanent lesson.

Each milestone uses a feature branch and small PR; no direct main push except the
user-requested initial README commit. Completion requires green CI, resolved mandatory
reviews, current documentation, and requirement-to-test evidence.
