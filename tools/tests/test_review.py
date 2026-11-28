# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Mrunmoy <mrunmoy@gmail.com>
"""Review authentication must be explicit and scoped to its child process."""

import importlib.util
import os
import tempfile
from pathlib import Path
import unittest
from unittest.mock import patch

spec = importlib.util.spec_from_file_location(
    "review", Path(__file__).resolve().parents[1] / "claude_pr_review.py"
)
review = importlib.util.module_from_spec(spec)
spec.loader.exec_module(review)


class ReviewAuthentication(unittest.TestCase):
    def test_subscription_ignores_api_credentials_only_in_child(self):
        original = {
            "ANTHROPIC_API_KEY": "test-key",
            "ANTHROPIC_AUTH_TOKEN": "test-token",
            "GH_TOKEN": "github-token",
            "PATH": "/bin",
        }
        with patch.dict(os.environ, original, clear=True), patch.object(review, "run_cmd") as run:
            review.run_claude("review this", "subscription")
            environment = run.call_args.kwargs["env"]
            self.assertNotIn("ANTHROPIC_API_KEY", environment)
            self.assertNotIn("ANTHROPIC_AUTH_TOKEN", environment)
            self.assertEqual(environment["GH_TOKEN"], "github-token")
            self.assertEqual(os.environ["ANTHROPIC_API_KEY"], "test-key")

    def test_default_preserves_configured_authentication(self):
        with patch.object(review, "run_cmd") as run:
            review.run_claude("review this", "default")
            self.assertIsNone(run.call_args.kwargs["env"])


class CompleteReview(unittest.TestCase):
    def test_diff_batches_preserve_every_file_and_line(self):
        first = "diff --git a/a b/a\n+++ b/a\n" + "[L1] +value\n" * 3
        second = "diff --git a/b b/b\n+++ b/b\n[L1] +other\n"
        chunks = review.split_diff(first + second, len(first))
        self.assertEqual("".join(chunks), first + second)
        self.assertEqual(len(chunks), 2)

    def test_oversized_file_fails_instead_of_truncating(self):
        with self.assertRaisesRegex(ValueError, "exceeds"):
            review.split_diff("diff --git a/a b/a\n" + "x" * 50, 30)

    def test_matching_pr_head_allows_review(self):
        with patch.object(review, "run_cmd", return_value="old-head\n"):
            review.verify_head("owner/repo", 1, "old-head")

    def test_malformed_batch_fails_explicitly_before_posting(self):
        for batch in (
            [],
            {"summary": "ok", "event": "COMMENT", "comments": ["bad"]},
            {"summary": "ok", "event": "COMMENT", "comments": None},
        ):
            with self.subTest(batch=batch):
                with self.assertRaisesRegex(ValueError, "Malformed review"):
                    review.validate_review(batch)

    def test_valid_batch_preserves_findings(self):
        batch = {
            "summary": "finding",
            "event": "COMMENT",
            "comments": [{"path": "tools/dev.py", "line": 4, "body": "Fix this"}],
        }
        self.assertEqual(review.validate_review(batch), batch)

    def test_standard_is_loaded_independently_of_cwd(self):
        with tempfile.TemporaryDirectory() as directory:
            previous = Path.cwd()
            try:
                os.chdir(directory)
                self.assertIn("coding standard", review.load_coding_standard())
            finally:
                os.chdir(previous)

    def test_missing_standard_fails_explicitly(self):
        with tempfile.TemporaryDirectory() as directory:
            with patch.object(review, "ROOT", Path(directory)):
                with self.assertRaises(FileNotFoundError):
                    review.load_coding_standard()

    def test_header_like_content_keeps_correct_file_and_lines(self):
        diff = (
            "diff --git a/file b/file\n--- a/file\n+++ b/file\n"
            "@@ -1 +1,2 @@\n--- old\n+++ b/not_a_header\n+next\n"
        )
        annotated, lines = review.parse_diff_with_line_numbers(diff)
        self.assertEqual(lines, {"file": {1, 2}})
        self.assertIn("[DEL] --- old", annotated)
        self.assertIn("[L1] +++ b/not_a_header", annotated)

    def test_invalid_json_fragment_has_clear_error(self):
        with self.assertRaisesRegex(RuntimeError, "Could not parse JSON"):
            review.extract_json_object("prose {not json} end")

    def test_batch_budget_is_bounded(self):
        patch_text = "diff --git a/a b/a\n+value\n"
        with self.assertRaisesRegex(ValueError, "batch budget"):
            review.split_diff(patch_text * 9, len(patch_text))

    def test_changed_pr_head_prevents_posting_stale_review(self):
        with patch.object(review, "run_cmd", return_value="new-head\n"):
            with self.assertRaisesRegex(RuntimeError, "head changed"):
                review.verify_head("owner/repo", 1, "old-head")


if __name__ == "__main__":
    unittest.main()
