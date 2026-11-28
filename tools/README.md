# Developer tools

- bootstrap.sh: diagnose prerequisites, enter pinned Nix, run host tests.
- dev.sh / dev.py: shared build and verification commands; run dev.sh help.
- doctor.sh: display tool availability, paths and versions.
- check_no_alloc.py: inspect archive/object undefined symbols; supports --nm.
- report_footprint.py: report archive section totals; supports --size.
- claude_pr_review.py: explicitly invoked GitHub review through an authenticated Claude CLI.
- tests/: behavioral unittest checks for tooling, run with dev.sh tool-tests.

See [development setup](../docs/DEVELOPMENT.md) for dependencies, commands and troubleshooting.
