# Machine Learning from Scratch — Modern C++20

Learn machine learning from first principles by deriving equations, working numerical
examples and building a C++20 library. The lessons connect the mathematics to tested
code and its memory and computational costs.

Predictable storage and separate training and inference components make the library
suitable for experiments such as sensor calibration and embedded inference. The build
infrastructure is ready; the first lesson introduces a one-input linear model. See
[progress](docs/PROGRESS.md) for the current status.

## Quick start

Prerequisites: Git, Bash, and Nix on Linux (Windows users: use WSL2). Install Git via
your distribution package manager and Nix via the [official installer](https://nixos.org/download/).
You do not need NixOS. Ubuntu/Debian users can install the initial prerequisites with
`sudo apt-get update && sudo apt-get install -y git curl ca-certificates`.

```bash
git clone https://github.com/Mrunmoy/machine-learning.git
cd machine-learning
./tools/bootstrap.sh
```

Bootstrap checks the platform and Nix installation, downloads pinned dependencies,
prints tool diagnostics, builds, and runs the host tests. Expect a successful CTest
summary and `Bootstrap complete`. First setup needs internet access and can take
several minutes; no compiler or GoogleTest installation is required separately.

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
compile/link smoke check. It stops on failure. Coverage is **N/A** until production components exist;
fixture coverage does not count as production coverage.

## Explore the project

- [Lessons](docs/lessons/README.md) and [roadmap](docs/IMPLEMENTATION_PLAN.md)
- [Setup, supported platforms and troubleshooting](docs/DEVELOPMENT.md)
- [Architecture](docs/ARCHITECTURE.md) and [design decisions](docs/DESIGN_DECISIONS.md)
- [Coding standard](docs/CODING_STANDARD.md), [testing](docs/TEST_STRATEGY.md)
  and [resource measurement](docs/MEMORY_BUDGET.md)

For contributions, see the [development and review workflow](docs/DEVELOPMENT.md#reviews).

[MIT licensed](LICENSE). Engineering conventions are adapted from the author's
[network-stack repository](https://github.com/Mrunmoy/charon).
