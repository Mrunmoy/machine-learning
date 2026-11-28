# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Mrunmoy <mrunmoy@gmail.com>
"""Footprint reports must never turn unrecognized output into zero usage."""

import importlib.util
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

spec = importlib.util.spec_from_file_location(
    "footprint", Path(__file__).resolve().parents[1] / "report_footprint.py"
)
footprint = importlib.util.module_from_spec(spec)
spec.loader.exec_module(footprint)


class FootprintParsing(unittest.TestCase):
    def test_archive_rows_are_summed(self):
        output = (
            "text data bss dec hex filename\n"
            "12 3 4 19 13 first.o (ex archive.a)\n"
            "5 0 2 7 7 second.o (ex archive.a)\n"
        )
        with patch.object(
            footprint.subprocess, "run", return_value=subprocess.CompletedProcess([], 0, output)
        ):
            self.assertEqual(footprint.archive_sizes(Path("archive.a")), (17, 3, 6))

    def test_missing_or_corrupt_rows_fail(self):
        for output in (
            "",
            "text data bss dec hex filename\n",
            "unexpected format\n",
            "12 3 4 19 13 first.o\ninvalid row\n",
        ):
            with self.subTest(output=output):
                with patch.object(
                    footprint.subprocess,
                    "run",
                    return_value=subprocess.CompletedProcess([], 0, output),
                ):
                    with self.assertRaises(ValueError):
                        footprint.archive_sizes(Path("archive.a"))

    def test_cli_reports_invalid_output_without_traceback(self):
        with tempfile.NamedTemporaryFile() as archive:
            with patch.object(footprint, "archive_sizes", side_effect=ValueError("bad format")):
                self.assertNotEqual(footprint.main([archive.name]), 0)
