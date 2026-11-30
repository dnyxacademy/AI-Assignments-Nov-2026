import json
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace as NS
from unittest.mock import patch

import agent_core as core


class FakeMessage:
    def __init__(self, content=None, tool_calls=None):
        self.content, self.tool_calls = content, tool_calls or []

    def model_dump(self, exclude_none=True):
        return {"role": "assistant", "content": self.content,
                "tool_calls": [{"id": call.id, "type": "function", "function": {
                    "name": call.function.name, "arguments": call.function.arguments}}
                               for call in self.tool_calls]} if self.tool_calls else {"role": "assistant", "content": self.content}


def tool_call(name, arguments, call_id="call1"):
    import json
    return NS(id=call_id, function=NS(name=name, arguments=json.dumps(arguments)))


class FakeClient:
    def __init__(self, messages):
        self.messages = list(messages)
        self.chat = NS(completions=self)

    def create(self, **kwargs):
        message = self.messages.pop(0)
        usage = NS(total_tokens=20, prompt_tokens=15, completion_tokens=5)
        return NS(choices=[NS(message=message)], usage=usage)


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

    def test_loop_answers_without_tools(self):
        client = FakeClient([FakeMessage("Hello.")])
        with tempfile.TemporaryDirectory() as directory, patch.object(core, "TRACE_PATH", Path(directory) / "trace.jsonl"):
            result = core.run_agent("Hello", client=client)
        self.assertEqual(result["answer"], "Hello.")
        self.assertEqual(result["steps"][0]["event"], "assistant")

    def test_loop_executes_one_tool_then_answers(self):
        client = FakeClient([FakeMessage(tool_calls=[tool_call("calculate", {"expression": "2 + 3"})]),
                             FakeMessage("The answer is 5.")])
        with tempfile.TemporaryDirectory() as directory, patch.object(core, "TRACE_PATH", Path(directory) / "trace.jsonl"):
            result = core.run_agent("What is 2 + 3?", client=client)
        self.assertEqual(result["answer"], "The answer is 5.")
        self.assertEqual(result["steps"][0]["tool"], "calculate")

    def test_loop_uses_two_tools_in_sequence(self):
        client = FakeClient([
            FakeMessage(tool_calls=[tool_call("calculate", {"expression": "2 + 3"}, "one")]),
            FakeMessage(tool_calls=[tool_call("lookup_study_notes", {"query": "active recall"}, "two")]),
            FakeMessage("5, and active recall means retrieval from memory.")])
        with tempfile.TemporaryDirectory() as directory, patch.object(core, "TRACE_PATH", Path(directory) / "trace.jsonl"):
            result = core.run_agent("Calculate 2 + 3 and explain active recall", client=client)
        self.assertEqual([step.get("tool") for step in result["steps"] if step["event"] == "tool"],
                         ["calculate", "lookup_study_notes"])

    def test_loop_stops_at_iteration_cap(self):
        client = FakeClient([FakeMessage(tool_calls=[tool_call("calculate", {"expression": "2 + 3"})])])
        with tempfile.TemporaryDirectory() as directory, patch.object(core, "TRACE_PATH", Path(directory) / "trace.jsonl"):
            result = core.run_agent("What is 2 + 3?", client=client, max_steps=1)
        self.assertIn("iteration limit", result["answer"])

    def test_side_effect_returns_exact_proposal_without_writing(self):
        client = FakeClient([FakeMessage(tool_calls=[tool_call("write_report", {
            "filename": "summary.md", "content": "Exact proposed content"})])])
        with tempfile.TemporaryDirectory() as directory, patch.object(core, "TRACE_PATH", Path(directory) / "trace.jsonl"), patch.object(core, "OUTPUT_DIR", Path(directory) / "out"):
            result = core.run_agent("Write a study summary", client=client)
        self.assertEqual(result["pending_action"], {"filename": "summary.md", "content": "Exact proposed content"})
        self.assertFalse((Path(directory) / "out" / "summary.md").exists())


if __name__ == "__main__":
    unittest.main()

