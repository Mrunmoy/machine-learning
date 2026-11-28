# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Mrunmoy <mrunmoy@gmail.com>
#
# Reusable CMake helpers for ml modules and per-module tests/ directories.

include_guard(GLOBAL)

function(ml_apply_warnings target)
    target_compile_options(${target} PRIVATE
        -Wall
        -Wextra
        -Wpedantic
        -Wconversion
        -Wsign-conversion
        -Wshadow
        -Werror
    )
endfunction()

function(ml_apply_coverage target)
    if(ML_ENABLE_COVERAGE)
        target_compile_options(${target} PRIVATE --coverage -O0 -g)
        target_link_options(${target} PUBLIC --coverage)
    endif()
endfunction()

function(ml_apply_sanitizers target)
    if(ML_ENABLE_SANITIZERS AND NOT CMAKE_CROSSCOMPILING)
        target_compile_options(${target} PRIVATE
            -fsanitize=address,undefined -fno-sanitize=vptr
            -fno-sanitize-recover=all -fno-omit-frame-pointer)
        target_link_options(${target} PUBLIC
            -fsanitize=address,undefined -fno-sanitize=vptr -fno-sanitize-recover=all)
    endif()
endfunction()

function(ml_apply_embedded_flags target)
    target_compile_options(${target} PRIVATE
        -fno-exceptions
        -fno-rtti
        -ffunction-sections
        -fdata-sections
    )
    ml_apply_sanitizers(${target})
endfunction()

function(ml_add_module name)
    cmake_parse_arguments(ARG
        "INTERFACE"
        "ALIAS"
        "SOURCES;PUBLIC_DEPS;PRIVATE_DEPS"
        ${ARGN}
    )

    if(NOT ARG_ALIAS)
        message(FATAL_ERROR "ml_add_module(${name}): ALIAS is required")
    endif()

    set(_inc_dir "${CMAKE_CURRENT_SOURCE_DIR}/include")
    set(_has_inc FALSE)
    if(EXISTS "${_inc_dir}")
        set(_has_inc TRUE)
    endif()

    if(ARG_INTERFACE)
        add_library(${name} INTERFACE)
        if(_has_inc)
            target_include_directories(${name} INTERFACE "${_inc_dir}")
        endif()
        target_compile_features(${name} INTERFACE cxx_std_20)
        if(ARG_PUBLIC_DEPS)
            target_link_libraries(${name} INTERFACE ${ARG_PUBLIC_DEPS})
        endif()
    else()
        add_library(${name} STATIC ${ARG_SOURCES})
        if(_has_inc)
            target_include_directories(${name} PUBLIC "${_inc_dir}")
        endif()
        target_compile_features(${name} PUBLIC cxx_std_20)
        ml_apply_warnings(${name})
        ml_apply_embedded_flags(${name})
        ml_apply_coverage(${name})
        if(ARG_PUBLIC_DEPS)
            target_link_libraries(${name} PUBLIC ${ARG_PUBLIC_DEPS})
        endif()
        if(ARG_PRIVATE_DEPS)
            target_link_libraries(${name} PRIVATE ${ARG_PRIVATE_DEPS})
        endif()
        set_property(GLOBAL APPEND PROPERTY ML_LIBRARY_TARGETS ${name})
    endif()

    add_library(${ARG_ALIAS} ALIAS ${name})
endfunction()

function(ml_tests_enabled module_name out_var)
    if(CMAKE_CROSSCOMPILING)
        set(${out_var} OFF PARENT_SCOPE)
        return()
    endif()

    string(TOUPPER "${module_name}" _mod_upper)
    set(_override_var "ML_BUILD_TESTS_${_mod_upper}")
    if(DEFINED ${_override_var})
        set(${out_var} ${${_override_var}} PARENT_SCOPE)
    else()
        set(${out_var} ${ML_BUILD_TESTS} PARENT_SCOPE)
    endif()
endfunction()

function(ml_add_tests module_name)
    string(TOUPPER "${module_name}" _mod_upper)
    set_property(GLOBAL APPEND PROPERTY ML_TEST_MODULES "${_mod_upper}")
    ml_tests_enabled("${module_name}" _enabled)
    if(NOT _enabled)
        return()
    endif()
    if(EXISTS "${CMAKE_CURRENT_SOURCE_DIR}/tests/CMakeLists.txt")
        add_subdirectory(tests)
    endif()
endfunction()

function(ml_add_test_executable name)
    cmake_parse_arguments(ARG
        ""
        ""
        "SOURCES;DEPS"
        ${ARGN}
    )

    add_executable(${name} ${ARG_SOURCES})
    target_compile_features(${name} PRIVATE cxx_std_20)
    ml_apply_warnings(${name})
    ml_apply_coverage(${name})
    ml_apply_sanitizers(${name})
    target_link_libraries(${name} PRIVATE ${ARG_DEPS} GTest::gtest_main GTest::gmock)
    gtest_discover_tests(${name} DISCOVERY_TIMEOUT 30)
endfunction()
