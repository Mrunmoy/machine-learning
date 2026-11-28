# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Mrunmoy <mrunmoy@gmail.com>
"""Regression contracts for inherited symbol scanning tools."""

import importlib.util
from pathlib import Path
import subprocess
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location("symbols", ROOT / "tools/check_no_alloc.py")
symbols = importlib.util.module_from_spec(spec)
spec.loader.exec_module(symbols)


class SymbolVerification(unittest.TestCase):
    def test_cross_tool_is_used_and_allocation_is_rejected(self):
        result = subprocess.CompletedProcess([], 0, "fixture.o:\n U malloc\n", "")
        with patch.object(symbols.subprocess, "run", return_value=result) as run:
            violations = symbols.check_archive(Path("fixture.a"), "arm-none-eabi-nm")
            self.assertEqual(run.call_args.args[0][0], "arm-none-eabi-nm")
            self.assertEqual(len(violations), 1)

    def test_arm_aligned_new_is_rejected(self):
        result = subprocess.CompletedProcess([], 0, "fixture.o:\n U _ZnwjSt11align_val_t\n", "")
        with patch.object(symbols.subprocess, "run", return_value=result):
            self.assertTrue(symbols.check_archive(Path("fixture.a")))

    def test_runtime_and_sized_aligned_symbols_are_rejected(self):
        forbidden = [
            "_ZdlPvmSt11align_val_t",
            "_ZdaPvjSt11align_val_t",
            "__cxa_rethrow",
            "__cxa_free_exception",
            "__gxx_personality_v0",
            "_Unwind_Resume",
            "_ZTVN10__cxxabiv117__class_type_infoE",
            "_ZTIi",
            "_ZSt20__throw_length_errorPKc",
            "__cxa_end_catch",
            "_Znwj",
            "_Znwm",
            "_Znaj",
            "_Znam",
            "_ZdlPv",
            "calloc",
            "realloc",
            "free",
            "__cxa_allocate_exception",
            "__cxa_throw",
            "_ZnwmRKSt9nothrow_t",
            "_ZnwjRKSt9nothrow_t",
            "_ZnamSt11align_val_t",
        ]
        for symbol in forbidden:
            with self.subTest(symbol=symbol):
                result = subprocess.CompletedProcess([], 0, "fixture.o:\n U " + symbol + "\n", "")
                with patch.object(symbols.subprocess, "run", return_value=result):
                    self.assertTrue(symbols.check_archive(Path("fixture.a")))

    def test_placement_new_is_allowed(self):
        for symbol in ("_ZnwmPv", "_ZnwjPv", "_ZnamPv", "_ZnajPv"):
            with self.subTest(symbol=symbol):
                result = subprocess.CompletedProcess([], 0, "fixture.o:\n U " + symbol + "\n", "")
                with patch.object(symbols.subprocess, "run", return_value=result):
                    self.assertFalse(symbols.check_archive(Path("fixture.a")))


if __name__ == "__main__":
    unittest.main()
