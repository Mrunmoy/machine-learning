# Machine Learning from Scratch — Modern C++20

An educational, embedded-compatible machine learning library developed from first
principles. **Current stage: infrastructure bootstrap; no ML algorithms implemented.**

Core requirements: no heap allocation, no exceptions, no RTTI, explicit ownership,
deterministic resource bounds, and independently testable components. Training and
inference remain separate. CMake + Ninja build the project; Nix supplies the tools.

## Quick start

Prerequisites: Git, Bash, and Nix on Linux (Windows users: use WSL2). Install Git via
your distribution package manager and Nix via the [official installer](https://nixos.org/download/).
You do not need NixOS. Ubuntu/Debian users can install the initial prerequisites with
`sudo apt-get update && sudo apt-get install -y git curl ca-certificates`.

```bash
git clone https://github.com/Mrunmoy/machine-learning.git
cd machine-learning
./tools/bootstrap.sh
./tools/dev.sh build
./tools/dev.sh test
```

Bootstrap checks the platform and Nix installation, downloads pinned dependencies,
prints tool diagnostics, builds, and runs the host tests. Expect a successful CTest
summary and `Bootstrap complete`. First setup needs internet access and can take
several minutes; no compiler or GoogleTest installation is required separately.
The installer is never run implicitly and system packages are never changed by our scripts.

## Common commands

```bash
./tools/dev.sh test host-release
./tools/dev.sh test host-sanitizers
./tools/dev.sh format-fix
./tools/dev.sh analysis
./tools/dev.sh coverage
./tools/dev.sh embedded
./tools/dev.sh verify
```

`verify` runs tooling tests, formatting, GCC/Clang/Release/sanitizer tests, static
analysis, size/allocation checks, coverage when production code exists, and an ARM
compile/link smoke check. It stops on failure. Coverage is **N/A** during bootstrap;
fixture coverage does not count as production coverage.

## Documentation

- [Project requirements](docs/PROJECT_BRIEF.md)
- [Development setup, troubleshooting and dependencies](docs/DEVELOPMENT.md)
- [Coding standard](docs/CODING_STANDARD.md) and [architecture](docs/ARCHITECTURE.md)
- [Testing strategy](docs/TEST_STRATEGY.md) and [bootstrap contracts](docs/BOOTSTRAP_CONTRACT.md)
- [Adoption decisions](docs/DESIGN_DECISIONS.md) and [implementation plan](docs/IMPLEMENTATION_PLAN.md)
- [Progress](docs/PROGRESS.md), [journal](docs/journal/m0-infrastructure.md), and [lessons](docs/lessons/README.md)
- [Requirements traceability](docs/REQUIREMENTS_TRACEABILITY.md) and [memory budget](docs/MEMORY_BUDGET.md)

Linux x86_64 is the initial verification platform. An aarch64-linux Nix shell is
defined but not yet validated. macOS and native Windows are not validated. The ARM
smoke target is not board firmware and does not establish on-device correctness.

## Contributing

Use feature branches and small PRs. Write failing behavioral tests before functional
implementation, record Red–Green–Refactor evidence, run `./tools/dev.sh verify`, and
update documentation. Allow three review rounds per chunk; resolve mandatory findings
before progressing. See [the review workflow](docs/DEVELOPMENT.md#reviews).

[MIT licensed](LICENSE). Engineering conventions are adapted from the author's
[network-stack repository](https://github.com/Mrunmoy/charon).
