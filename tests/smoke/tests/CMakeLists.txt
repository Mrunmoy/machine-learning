# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Mrunmoy <mrunmoy@gmail.com>
ml_add_test_executable(test_smoke SOURCES test_smoke.cpp DEPS ml::smoke)
add_test(NAME consumer_integration COMMAND ml_embedded_consumer)
