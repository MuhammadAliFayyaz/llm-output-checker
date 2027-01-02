import unittest

from checker import check_response
from prompt_builder import build_prompt


class PromptBuilderTests(unittest.TestCase):
    def test_trims_question(self):
        self.assertTrue(build_prompt("  What is Python?  ").startswith(
            "Question: What is Python?\n"
        ))

    def test_rejects_blank(self):
        with self.assertRaises(ValueError):
            build_prompt("   ")

    def test_requests_expected_fields(self):
        prompt = build_prompt("What is Python?")
        self.assertIn('"answer": nonempty text', prompt)
        self.assertIn('"sources": a list', prompt)
        self.assertIn("Return only a JSON object", prompt)

    def test_example_response_matches_checker(self):
        # This fixture is an illustrative response, not model output.
        example = '{"answer":"Python is a programming language.","sources":[]}'
        self.assertTrue(check_response(example).startswith("Valid:"))

    def test_example_wrong_sources_type(self):
        example = '{"answer":"Python is a programming language.","sources":"notes"}'
        self.assertIn("sources must be a list", check_response(example))


if __name__ == "__main__":
    unittest.main()
