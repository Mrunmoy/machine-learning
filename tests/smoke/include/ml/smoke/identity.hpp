// SPDX-License-Identifier: MIT
// Copyright (c) 2026 Mrunmoy <mrunmoy@gmail.com>
#pragma once
/** @file identity.hpp
 *  @brief Infrastructure-only fixture; not a production ML API.
 */
#include <concepts>
namespace ml::smoke
{
/** @brief Return an input unchanged to exercise a constrained public template.
 *  @param value Input value.
 *  @return The same value; no storage or dependencies are acquired.
 */
template <std::integral T>
[[nodiscard]] constexpr T identity(const T value) noexcept
{
    return value;
}
/** @brief Exercise a compiled fixture and its instantiated header.
 *  @return Zero on successful fixture evaluation.
 */
[[nodiscard]] int check() noexcept;
} // namespace ml::smoke
