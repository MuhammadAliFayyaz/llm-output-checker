import unittest

from checker import check_response


class CheckerTests(unittest.TestCase):
    def test_valid(self):
        self.assertTrue(check_response('{"answer":"Example","sources":[]}').startswith("Valid:"))

    def test_valid_with_sources(self):
        self.assertTrue(check_response('{"answer":"Example","sources":["document.pdf"]}').startswith("Valid:"))

    def test_bad_json(self):
        self.assertIn("not valid JSON", check_response("{"))

    def test_not_object(self):
        self.assertIn("JSON object", check_response("[]"))

    def test_missing_answer(self):
        self.assertIn("answer must", check_response('{"sources":[]}'))

    def test_blank_answer(self):
        self.assertIn("answer must", check_response('{"answer":"  ","sources":[]}'))

    def test_wrong_sources_type(self):
        self.assertIn("sources must", check_response('{"answer":"Example","sources":"file"}'))

    def test_bad_source(self):
        self.assertIn("each source", check_response('{"answer":"Example","sources":[42]}'))


if __name__ == "__main__":
    unittest.main()
