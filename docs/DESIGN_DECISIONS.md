# Design decisions

Engineering conventions derive from the [network-stack repository](https://github.com/Mrunmoy/charon)
at commit `ab52a3420198830c0f68f2d71b3aaf5bf3350fd4`.

## ADR-001: C++20 and bounded resources

C++20 provides concepts, spans and compile-time evaluation while supporting the
selected embedded toolchain. The core uses explicit ownership without dynamic
allocation, exceptions or RTTI. Host tooling and tests can use allocating libraries.

## ADR-002: Nix tools, CMake builds

A committed Nix lockfile pins compilers, GoogleTest, analysis and ARM tools together.
Nix supports native debugging without maintaining a second container environment;
the trade-off is an initial Nix installation and dependency download. CMake remains
usable independently, with version 3.21 required for preset schema version 3.

## ADR-003: Domain adaptations

The project retains the reference's build and coding conventions, with `ml`/`ML`
namespace and configuration prefixes. Networking protocols and reactor/platform
abstractions are omitted. Equation and requirement identifiers replace RFC traceability.
The [ML architecture](ARCHITECTURE.md) defines the dependency direction: inference
depends only on numerical components and shared contracts, so applications can omit
training code. Platform adapters sit outside the core.

## ADR-004: Verification across toolchains

GCC, Clang, sanitizers, static analysis and cross-compilation catch different classes
of defects. All enabled clang-tidy diagnostics are fatal, and sanitizer compile flags
disable recovery so failures propagate even outside the presets.

Production C++ requires at least 90% line and branch coverage; tests and dependencies
are excluded. Changes to coverage exclusions require documented review.
An empty production tree reports N/A. Templates need representative
consumer instantiations because symbol scanning cannot inspect uninstantiated code.
Scanning also cannot prove the absence of indirect allocation, so contracts and
dependencies need review.

## ADR-005: Dependency discovery and CI

GoogleTest comes from pinned Nix packages rather than a configure-time download.
Manual builds supply its CMake package. GitHub-hosted Ubuntu runs clean, unprivileged
builds; manual Claude reviews use a separately provisioned trusted runner.

## ADR-006: Cortex-M4 compile/link fixture

The initial embedded check uses Cortex-M4 soft-float, `-nostdlib` and an explicit
fixture entry point. It retains symbols for allocation scanning, linker maps and
compiler stack-usage output. Board startup, vendor SDK integration and runtime
measurements belong to a future board port.
