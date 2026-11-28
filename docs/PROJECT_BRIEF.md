# Project overview

This project explores machine learning from first principles through mathematical
lessons and a reusable C++20 library. Derivations and worked examples connect each
algorithm to its implementation and tests, making numerical behavior and resource
costs visible.

The library is designed for predictable execution with caller-owned storage and
separate training and inference components. Sensor calibration and inference on
resource-constrained devices are potential applications. The core remains independent
of operating systems, RTOS APIs and vendor SDKs.

The learning material begins with a one-input linear model. See the
[lessons](lessons/README.md) and [progress](PROGRESS.md) for available material and status.

[Architecture](ARCHITECTURE.md) defines component boundaries and contracts;
[the coding standard](CODING_STANDARD.md) covers implementation conventions.
[Testing](TEST_STRATEGY.md) and [resource measurement](MEMORY_BUDGET.md) describe how
correctness and embedded suitability are assessed. The [design decisions](DESIGN_DECISIONS.md)
explain the toolchain and engineering choices.
