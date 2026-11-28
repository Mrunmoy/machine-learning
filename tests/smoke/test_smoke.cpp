// SPDX-License-Identifier: MIT
// Copyright (c) 2026 Mrunmoy <mrunmoy@gmail.com>
#include "ml/smoke/identity.hpp"

#include <gtest/gtest.h>
TEST(infrastructure, public_consumer_contract)
{
    static_assert(ml::smoke::identity(7) == 7);
    EXPECT_EQ(ml::smoke::check(), 0);
}
