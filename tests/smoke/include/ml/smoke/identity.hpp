// SPDX-License-Identifier: MIT
// Copyright (c) 2026 Mrunmoy <mrunmoy@gmail.com>
#pragma once
#include <concepts>
namespace ml::smoke
{
// Instantiated by the consumer to exercise public template compilation.
template <std::integral T>
[[nodiscard]] constexpr T identity(const T value) noexcept
{
    return value;
}
/// Returns zero when the compiled fixture evaluates successfully.
[[nodiscard]] int check() noexcept;
} // namespace ml::smoke
