# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Mrunmoy <mrunmoy@gmail.com>
ml_add_module(ml_smoke ALIAS ml::smoke SOURCES smoke.cpp)
add_executable(ml_embedded_consumer consumer.cpp)
target_link_libraries(ml_embedded_consumer PRIVATE ml::smoke)
ml_apply_warnings(ml_embedded_consumer)
ml_apply_embedded_flags(ml_embedded_consumer)
ml_apply_coverage(ml_embedded_consumer)
if(CMAKE_CROSSCOMPILING)
    target_link_options(ml_embedded_consumer PRIVATE -nostdlib -Wl,-e,main
        "-Wl,-Map=${CMAKE_CURRENT_BINARY_DIR}/consumer.map")
endif()
if(ML_BUILD_TESTS AND NOT CMAKE_CROSSCOMPILING)
    ml_add_test_executable(test_smoke SOURCES test_smoke.cpp DEPS ml::smoke)
    add_test(NAME consumer_integration COMMAND ml_embedded_consumer)
endif()
