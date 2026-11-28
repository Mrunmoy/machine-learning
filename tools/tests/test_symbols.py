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

    def test_placement_new_is_allowed(self):
        result = subprocess.CompletedProcess([], 0, "fixture.o:\n U _ZnwmPv\n", "")
        with patch.object(symbols.subprocess, "run", return_value=result):
            self.assertFalse(symbols.check_archive(Path("fixture.a")))


if __name__ == "__main__":
    unittest.main()
