# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Mrunmoy <mrunmoy@gmail.com>
cmake_minimum_required(VERSION 3.21)
project(ml VERSION 0.1.0 DESCRIPTION "Embedded-compatible machine learning in C++20" LANGUAGES CXX)
set(CMAKE_CXX_STANDARD 20)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_CXX_EXTENSIONS OFF)
# Nix compiler wrappers inject standard include paths at execution time. Export
# those paths explicitly so clang-tidy can replay the compilation database.
option(ML_EXPORT_ANALYSIS_INCLUDES "Expose wrapper include paths for clang-tidy" OFF)
if(ML_EXPORT_ANALYSIS_INCLUDES)
    set(CMAKE_CXX_STANDARD_INCLUDE_DIRECTORIES ${CMAKE_CXX_IMPLICIT_INCLUDE_DIRECTORIES})
endif()
option(ML_BUILD_TESTS "Build host unit and integration tests" ON)
option(ML_BUILD_SMOKE "Build infrastructure consumer fixtures" ON)
option(ML_ENABLE_SANITIZERS "Enable host ASan and UBSan" OFF)
option(ML_ENABLE_COVERAGE "Instrument host production coverage" OFF)
list(APPEND CMAKE_MODULE_PATH "${CMAKE_CURRENT_SOURCE_DIR}/cmake")
include(ml)
if(NOT CMAKE_SIZE)
    find_program(CMAKE_SIZE NAMES size REQUIRED)
endif()
if(ML_ENABLE_COVERAGE AND (CMAKE_CROSSCOMPILING OR ML_ENABLE_SANITIZERS))
    message(FATAL_ERROR "Coverage requires a separate native, non-sanitized build")
endif()
set(_ml_host_tests ${ML_BUILD_TESTS})
get_cmake_property(_ml_cache_variables CACHE_VARIABLES)
foreach(_variable IN LISTS _ml_cache_variables)
    if(_variable MATCHES "^ML_BUILD_TESTS_.+" AND ${_variable})
        set(_ml_host_tests ON)
    endif()
endforeach()
if(_ml_host_tests AND NOT CMAKE_CROSSCOMPILING)
    enable_testing()
    include(GoogleTest)
    find_package(GTest CONFIG REQUIRED)
endif()
find_package(Python3 REQUIRED COMPONENTS Interpreter)
add_subdirectory(src)
if(ML_BUILD_SMOKE)
    add_subdirectory(tests)
endif()
get_property(_ml_libs GLOBAL PROPERTY ML_LIBRARY_TARGETS)
if(_ml_libs)
    set(_lib_files "")
    foreach(_lib IN LISTS _ml_libs)
        list(APPEND _lib_files "$<TARGET_FILE:${_lib}>")
    endforeach()
    add_custom_target(ml_verify_no_alloc
        COMMAND "${Python3_EXECUTABLE}" "${PROJECT_SOURCE_DIR}/tools/check_no_alloc.py"
            --nm "${CMAKE_NM}" ${_lib_files}
        DEPENDS ${_ml_libs} VERBATIM)
    add_custom_target(ml_report_footprint
        COMMAND "${Python3_EXECUTABLE}" "${PROJECT_SOURCE_DIR}/tools/report_footprint.py"
            --size "${CMAKE_SIZE}" ${_lib_files}
        DEPENDS ${_ml_libs} VERBATIM)
    if(_ml_host_tests AND NOT CMAKE_CROSSCOMPILING)
        add_test(NAME ml_no_dynamic_allocation
            COMMAND "${Python3_EXECUTABLE}" "${PROJECT_SOURCE_DIR}/tools/check_no_alloc.py"
                --nm "${CMAKE_NM}" ${_lib_files})
    endif()
endif()
