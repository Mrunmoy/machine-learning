# Architecture and component contracts

## Dependency direction

```mermaid
flowchart TD
    app[Application composition root] --> inference[Inference components]
    app --> training[Optional training components]
    app --> host[Host tooling / platform adapters]
    training --> numeric[Numerical components]
    inference --> numeric
    numeric --> core[Minimal shared contracts]
```

These are intended boundaries, not implemented modules. Inference does not depend on
training, host tooling, filesystems, RTOS APIs or vendor SDKs. Production components
live under `src/<component>` with public headers under `include/ml/<component>` and
co-located `tests/`. Target aliases are `ml::<component>`; dependency edges are explicit
in CMake. Each component must be understandable and testable independently.

State belongs to caller-owned objects. Use value semantics, RAII and explicit spans
or fixed-capacity storage. No mutable global state, singleton services, hidden heap,
circular dependencies or unbounded loops. Inject dependencies only at real boundaries;
prefer constrained templates/static policies when appropriate. Do not add abstractions
or patterns without a concrete substitutability requirement.

Each future component contract documents input shape, scalar type, units, valid ranges,
aliasing, ownership/lifetime, output/error behavior, mutation on failure, numerical
assumptions, workspace size/alignment, operation bounds, and thread/reentrancy rules.
Training iterations and workspace must have explicit limits. Host allocation is kept
outside core targets. Error/result designs will be selected under TDD when needed;
no network-specific result/container code is copied speculatively.

Public templates must be instantiated in embedded-compatible consumer fixtures;
interface targets alone cannot enforce consumer compile flags or be scanned as archives.
Core consumers must compile with no exceptions/RTTI. Raw storage lifetime/alignment
and buffer lengths are explicit; no unchecked type punning.
