# Machine Learning from Scratch — Modern C++20

## 1. Project vision

Build a lightweight, production-quality, hardware-independent machine learning library from first principles, suitable for resource-constrained embedded systems.

This project has two equally important objectives:

- Learn machine learning mathematics and algorithms from first principles.
- Build a professionally engineered, reusable, maintainable and thoroughly tested C++20 library.

This is not a disposable proof of concept.

## 2. Reference engineering repository

The existing networking stack implementation is the reference repository for engineering practices:

`~/sandbox/cpp/network-stack/`

Before establishing the project infrastructure, inspect the reference repository and identify its:

- Coding standards and conventions.
- Architectural rules.
- Directory and component organisation.
- CMake configuration and presets.
- Build profiles.
- Compiler and cross-compilation toolchains.
- CI/CD workflows.
- Static analysis configuration.
- Formatting rules.
- Testing infrastructure.
- Code coverage requirements.
- Documentation conventions.
- Pull request and review workflows.
- Development journals and progress tracking.

Reuse these standards wherever applicable. Do not invent alternative conventions when established conventions already exist.

The networking stack repository must remain read-only during this process.

Document any intentional deviations and obtain approval before introducing them.

The explicit language-standard override for this project is C++20.

## 3. Non-negotiable architectural principles

- Strict adherence to SOLID principles.
- High cohesion and loose coupling.
- Explicit dependency injection.
- Composition over inheritance.
- Separation of concerns.
- Dependency inversion at architectural boundaries.
- Single responsibility for every component.
- Hardware-independent core library.
- Deterministic and predictable resource consumption.
- Clear ownership and lifetime management.
- Explicit, well-defined component contracts.
- Independent component testability.

**Tightly coupled code is unacceptable.**

Never introduce:

- Hidden dependencies.
- Global mutable state.
- Singleton-based service dependencies.
- Circular dependencies.
- Direct hardware dependencies in the core library.
- Concrete implementation dependencies where substitutability is required.
- God classes.
- Unnecessary inheritance hierarchies.
- Business logic mixed with infrastructure.
- Training logic unnecessarily coupled to inference logic.

Every component must be independently understandable, replaceable and testable.

## 4. Modern C++20

Use modern C++20 language features where they improve correctness, readability, maintainability or performance.

Consider:

- Concepts and constraints.
- Templates and compile-time polymorphism.
- Policy-based design.
- `constexpr` and `consteval`.
- `std::span`.
- `std::array`.
- Strongly typed enumerations.
- RAII.
- Value semantics.
- Move semantics.
- Type traits.
- Compile-time validation.
- `[[nodiscard]]`.
- Designated initialisers.

Avoid language features that introduce unnecessary complexity or unpredictable runtime costs.

The core library must support builds with:

- Exceptions disabled.
- RTTI disabled.
- No dynamic memory allocation.

Host-side tooling may use dynamic allocation where appropriate, but must remain outside the embedded-compatible core.

## 5. Design patterns

Use established modern software design patterns where they solve a genuine architectural problem.

Applicable patterns include:

- Strategy.
- Policy-based design.
- Adapter.
- Factory.
- Observer.
- State.
- Command.
- Facade.
- Composite.
- Chain of Responsibility.
- Reactor.
- Object Pool.
- RAII-based resource management.

Prefer compile-time strategies and static polymorphism when appropriate for embedded execution.

Do not introduce patterns merely for the sake of using patterns.

Document the rationale, trade-offs and alternatives for significant architectural decisions.

## 6. Test-driven development — mandatory

All functional development must follow TDD.

The required development cycle is:

1. Define requirements and expected behaviour.
2. Document the mathematical or architectural design.
3. Define component contracts.
4. Write failing tests.
5. Verify that the tests fail for the intended reason.
6. Implement the minimum functionality required.
7. Verify that the tests pass.
8. Refactor while maintaining passing tests.
9. Run the complete verification pipeline.
10. Update documentation and the development journal.

Follow the Red–Green–Refactor cycle.

Do not implement functionality first and write tests retrospectively.

Tests must verify behaviour rather than unnecessarily depend on internal implementation details.

Use the testing framework and conventions established in the networking stack repository.

## 7. Mathematical verification

Machine learning algorithms require additional verification beyond conventional software testing.

Tests must cover, where applicable:

- Manually calculated numerical examples.
- Forward-pass correctness.
- Loss function correctness.
- Analytical gradient correctness.
- Numerical gradient checking.
- Parameter updates.
- Convergence.
- Numerical stability.
- Floating-point tolerances.
- Boundary conditions.
- Invalid inputs.
- Zero-valued inputs.
- Overflow and underflow.
- Deterministic behaviour.
- Memory consumption.
- Training and inference consistency.

Every mathematical implementation must be traceable to its documented equations.

## 8. Coding standards

Inherit the coding standards from the networking stack reference repository.

Preserve established conventions, including where applicable:

- Allman brace style.
- Four-space indentation.
- 100-column line limit.
- Explicit type conversions.
- Fixed-width integer types where appropriate.
- Early returns.
- Consistent naming conventions.
- Consistent header and source organisation.
- Alphabetically organised include groups.
- `#pragma once`.
- No `using namespace std;`.

Reuse the existing formatting and static analysis configuration rather than independently recreating it.

## 9. Build systems and toolchains

Reuse the networking stack's build infrastructure and profile conventions wherever applicable.

Support:

- Native Linux development.
- GCC.
- Clang.
- Debug and release configurations.
- Unit and integration testing.
- Sanitizer configurations.
- Code coverage.
- Static analysis.
- Embedded cross-compilation.

Future embedded targets may include:

- ARM Cortex-M4.
- ARM Cortex-M7.
- RP2040.
- ESP32.
- Other resource-constrained platforms.

The core library must not depend on a particular operating system, RTOS, processor architecture or vendor SDK.

Platform-specific functionality must remain behind explicit architectural boundaries.

## 10. Continuous integration

Reuse the applicable CI profiles and quality gates from the networking stack.

CI must verify:

- Successful compilation.
- Unit tests.
- Integration tests.
- Formatting compliance.
- Static analysis.
- Compiler warnings.
- Sanitizer results.
- Code coverage.
- Supported toolchain compatibility.
- Embedded compatibility where applicable.

Do not weaken existing quality gates simply to make a build pass.

Changes that fail mandatory quality gates are not complete.

## 11. Development and review workflow

Follow the established networking stack development workflow.

- Divide development into small, reviewable milestones.
- Prefer incremental and stacked pull requests where practical.
- Maintain a development journal and progress tracker.
- Record architectural decisions.
- Preserve requirement-to-test traceability.
- Use the established automated code review workflow, including Claude reviews where available.
- Allow three review rounds per development chunk.
- Resolve review findings before progressing to subsequent work.
- Avoid unrelated changes within a milestone.

## 12. Educational workflow

The agent must act as both an engineering collaborator and a tutor.

For every new ML algorithm:

1. Explain the problem being solved.
2. Introduce the mathematical model.
3. Derive the equations from first principles.
4. Explain every mathematical operation.
5. Work through a numerical example manually.
6. Translate the mathematics into C++.
7. Establish component contracts.
8. Develop tests using TDD.
9. Implement the algorithm collaboratively.
10. Verify correctness.
11. Discuss embedded resource requirements.
12. Document the completed lesson.

Do not implement advanced algorithms ahead of the user's learning progression.

Infrastructure, repetitive engineering work and tooling may be automated.

Fundamental machine learning algorithms must remain collaborative and educational.

Never hide important mathematical operations behind external ML libraries.

## 13. Documentation

Maintain documentation as a first-class project deliverable.

Documentation must include:

- Mathematical lessons using Markdown and LaTeX.
- Worked numerical examples.
- Algorithm derivations.
- Architecture diagrams.
- Component contracts.
- Architecture decision records.
- Testing strategies.
- Memory and computational complexity.
- Build and deployment instructions.
- Development journal.
- Progress tracker.

The repository is the permanent source of truth for both engineering and learning.

## 14. Definition of done

A feature is complete only when:

- Its requirements are documented.
- Its mathematics is understood and documented.
- Its architecture complies with the project principles.
- Tests were developed before implementation.
- All required tests pass.
- CI quality gates pass.
- No unnecessary coupling has been introduced.
- Review findings have been resolved.
- Documentation is current.
- The development journal is updated.

Working code alone is not sufficient.

## 15. Initial agent assignment

Inspect the networking stack reference repository in read-only mode.

Produce a proposed infrastructure and engineering standards adoption plan identifying:

- Files and configurations that can be reused.
- Existing build and CI profiles.
- Coding standards.
- Testing conventions.
- Architectural rules.
- Required C++20 adaptations.
- Any proposed deviations and their justification.

Present this plan for approval before making substantial repository changes.

Do not begin implementing machine learning algorithms during the infrastructure bootstrap phase.