# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Mrunmoy <mrunmoy@gmail.com>
"""Exercise real compiler/tool failures in the pinned developer environment."""

import json
import os
from pathlib import Path
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[2]


def run_tool(command, **kwargs):
    """Bound external checks and preserve captured diagnostics on failure."""
    kwargs.setdefault("timeout", 300)
    kwargs.setdefault("text", True)
    try:
        return subprocess.run(command, **kwargs)
    except (subprocess.CalledProcessError, subprocess.TimeoutExpired) as error:
        raise AssertionError(
            f"Tool failed: {command}\nstdout: {error.stdout}\nstderr: {error.stderr}"
        ) from error


@unittest.skipUnless(os.environ.get("ML_DEV_SHELL") == "1", "requires pinned Nix tools")
class QualityGates(unittest.TestCase):
    def test_non_naming_analysis_violation_fails(self):
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "violation.cpp"
            source.write_text("int global_state = 0;\nint main() { return global_state; }\n")
            result = run_tool(
                [
                    "clang-tidy",
                    str(source),
                    f"--config-file={ROOT / '.clang-tidy'}",
                    "--",
                    "-std=c++20",
                ],
                capture_output=True,
                text=True,
            )
            self.assertIn("avoid-non-const-global-variables", result.stdout + result.stderr)
            self.assertNotEqual(result.returncode, 0)

    def test_undefined_behavior_is_fatal_without_preset_environment(self):
        with tempfile.TemporaryDirectory() as directory:
            fixture = Path(directory)
            (fixture / "main.cpp").write_text(
                "int main() { volatile unsigned int shift = 32; "
                "volatile unsigned int result = 1U << shift; (void)result; return 0; }\n"
            )
            (fixture / "CMakeLists.txt").write_text(
                "cmake_minimum_required(VERSION 3.21)\nproject(gate LANGUAGES CXX)\n"
                f'include("{ROOT / "cmake/ml.cmake"}")\n'
                "set(ML_ENABLE_SANITIZERS ON)\nadd_executable(gate main.cpp)\n"
                "ml_apply_embedded_flags(gate)\n"
            )
            run_tool(
                ["cmake", "-S", directory, "-B", str(fixture / "build"), "-G", "Ninja"],
                check=True,
                capture_output=True,
            )
            run_tool(["cmake", "--build", str(fixture / "build")], check=True, capture_output=True)
            environment = os.environ.copy()
            environment.pop("UBSAN_OPTIONS", None)
            environment.pop("ASAN_OPTIONS", None)
            result = run_tool(
                [str(fixture / "build/gate")], env=environment, text=True, capture_output=True
            )
            self.assertIn("shift exponent", result.stderr)
            self.assertNotEqual(result.returncode, 0)

    def test_module_switches_control_registered_tests(self):
        # An explicit module switch overrides the global default.
        for global_enabled, module_enabled in (
            ("ON", "OFF"),
            ("OFF", "ON"),
            ("OFF", "OFF"),
            ("ON", "ON"),
        ):
            with self.subTest(global_enabled=global_enabled, module_enabled=module_enabled):
                with tempfile.TemporaryDirectory() as directory:
                    run_tool(
                        [
                            "cmake",
                            "-S",
                            str(ROOT),
                            "-B",
                            directory,
                            "-G",
                            "Ninja",
                            f"-DML_BUILD_TESTS={global_enabled}",
                            f"-DML_BUILD_TESTS_SMOKE={module_enabled}",
                        ],
                        check=True,
                        capture_output=True,
                    )
                    run_tool(["cmake", "--build", directory], check=True, capture_output=True)
                    result = run_tool(
                        ["ctest", "--test-dir", directory, "--show-only=json-v1"],
                        check=True,
                        text=True,
                        capture_output=True,
                    )
                    names = [test["name"] for test in json.loads(result.stdout)["tests"]]
                    self.assertEqual(
                        "infrastructure.public_consumer_contract" in names, module_enabled == "ON"
                    )

    def test_unknown_module_override_fails_configuration(self):
        with tempfile.TemporaryDirectory() as directory:
            result = run_tool(
                [
                    "cmake",
                    "-S",
                    str(ROOT),
                    "-B",
                    directory,
                    "-G",
                    "Ninja",
                    "-DML_BUILD_TESTS=OFF",
                    "-DML_BUILD_TESTS_SMOKES=ON",
                ],
                text=True,
                capture_output=True,
                timeout=60,
            )
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("Unknown module test override", result.stderr)
