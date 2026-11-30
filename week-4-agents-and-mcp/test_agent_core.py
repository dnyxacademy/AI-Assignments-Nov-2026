import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import agent_core as core


class AgentCoreTests(unittest.TestCase):
    def test_calculator_arithmetic(self):
        self.assertEqual(core.safe_calculate("(18 + 6) / 3"), "8.0")

    def test_calculator_rejects_names_and_calls(self):
        for expression in ("__import__('os').system('whoami')", "x + 2"):
            with self.assertRaises(ValueError):
                core.safe_calculate(expression)

    def test_calculator_rejects_large_exponent(self):
        with self.assertRaises(ValueError):
            core.safe_calculate("2 ** 99")

    def test_lookup_returns_relevant_passage(self):
        hits = core.lookup_study_notes("active recall memory", 3)
        self.assertTrue(hits)
        self.assertIn("Active recall", hits[0]["passage"])

    def test_lookup_validates_k(self):
        with self.assertRaises(ValueError):
            core.lookup_study_notes("study", 99)

    def test_write_requires_confirmation(self):
        result = core.write_report("result.md", "hello", confirmed=False)
        self.assertIn("Confirmation required", result)

    def test_write_rejects_path_traversal(self):
        with self.assertRaises(ValueError):
            core.write_report("../.env", "bad", confirmed=True)

    def test_write_creates_only_allowed_suffix(self):
        with tempfile.TemporaryDirectory() as directory:
            with patch.object(core, "OUTPUT_DIR", Path(directory)):
                self.assertIn("Wrote result.md", core.write_report("result.md", "hello", confirmed=True))
                self.assertEqual((Path(directory) / "result.md").read_text(), "hello")
                with self.assertRaises(ValueError):
                    core.write_report("result.py", "bad", confirmed=True)

    def test_question_validation(self):
        with self.assertRaises(ValueError):
            core.run_agent(" ")

    def test_iteration_cap_validation(self):
        with self.assertRaises(ValueError):
            core.run_agent("hello", max_steps=6)


if __name__ == "__main__":
    unittest.main()

