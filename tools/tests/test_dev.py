# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Mrunmoy <mrunmoy@gmail.com>
"""Behavioral tests for developer tooling; written before implementation."""
import importlib.util
from pathlib import Path
import subprocess
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location("dev", ROOT / "tools/dev.py")
dev = importlib.util.module_from_spec(spec)
spec.loader.exec_module(dev)


class DeveloperCommands(unittest.TestCase):
    def test_unknown_command_fails_without_running_anything(self):
        with patch.object(dev, "run") as run:
            self.assertNotEqual(dev.main(["unknown"]), 0)
            run.assert_not_called()

    def test_build_failure_is_propagated(self):
        with patch.object(dev, "run", side_effect=subprocess.CalledProcessError(7, "cmake")):
            self.assertEqual(dev.main(["build"]), 7)

    def test_test_command_builds_before_running_ctest(self):
        with patch.object(dev, "run") as run:
            self.assertEqual(dev.main(["test", "host-release"]), 0)
            self.assertEqual(run.call_args_list[0].args[0], ["cmake", "--preset", "host-release"])
            self.assertEqual(run.call_args_list[1].args[0], ["cmake", "--build", "--preset", "host-release"])
            self.assertEqual(run.call_args_list[2].args[0], ["ctest", "--preset", "host-release"])

    def test_commands_run_from_repository_root(self):
        with patch.object(dev.subprocess, "run") as run:
            dev.run(["cmake", "--version"])
            self.assertEqual(run.call_args.kwargs["cwd"], ROOT)
            self.assertTrue(run.call_args.kwargs["check"])

    def test_empty_production_tree_has_no_coverage_claim(self):
        with patch.object(dev, "production_files", return_value=[]), patch.object(dev, "run") as run:
            self.assertEqual(dev.main(["coverage"]), 0)
            run.assert_not_called()

    def test_coverage_gate_uses_approved_thresholds(self):
        with patch.object(dev, "production_files", return_value=[ROOT / "src/example.hpp"]), patch.object(dev, "run") as run:
            self.assertEqual(dev.main(["coverage"]), 0)
            command = run.call_args_list[-1].args[0]
            self.assertEqual(command[command.index("--fail-under-line") + 1], "90")
            self.assertEqual(command[command.index("--fail-under-branch") + 1], "90")


if __name__ == "__main__":
    unittest.main()
