# Project instructions

Read docs/PROJECT_BRIEF.md, docs/CODING_STANDARD.md, docs/ARCHITECTURE.md and
current docs/PROGRESS.md before functional work. The networking reference stays read-only.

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

## Documentation and code hygiene

Keep work instructions separate from project artifacts. Do not copy prompts, agent
instructions, review feedback or temporary conversational context into documentation,
code or comments. Include implementation constraints only where they help the reader.

Write concise, natural documentation for its intended audience. Preserve useful content;
omit obvious statements, repetition, boilerplate, defensive disclaimers and compliance
narration. Add headings, files and abstractions only when they serve a clear purpose.

The README should introduce the project's purpose, learning journey, applications and
setup. Let learning lead the narrative, with embedded experimentation as a potential
application. Link to detailed documentation instead of repeating briefs or workflows.

Prefer expressive names and self-documenting code. Comments should explain rationale,
mathematics, invariants or non-obvious behaviour, rather than narrate the code.
Before submitting changes, review every addition for relevance, clarity and redundancy.
