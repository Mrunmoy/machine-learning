# Project instructions

Read docs/PROJECT_BRIEF.md, docs/CODING_STANDARD.md, docs/ARCHITECTURE.md and
current docs/PROGRESS.md before functional work. The project brief records the user's
engineering and educational requirements. The networking reference stays read-only.

Use C++20, allocation-free exception-free RTTI-free core components, explicit ownership,
dependency injection and downward-only dependencies. Training must not be required by
inference. Follow tests-first Red–Green–Refactor and document intended failing evidence.

Use ./tools/dev.sh for the locked Nix environment and ./tools/dev.sh verify before a PR.
Every component needs a README, contracts, co-located tests and requirement/equation
traceability. Maintain the journal and progress log. No direct main pushes; use small
feature PRs, allow three review rounds, and resolve mandatory findings before continuing.

Teach each algorithm collaboratively: derive equations, work a manual example, explain
operations, define contracts, then implement under TDD. Do not implement algorithms
ahead of the user's learning progression. Infrastructure may be automated.
