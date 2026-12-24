import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from record_validator import parse_head, split_record, validate_head, validate_text

VALID = """---
id: rec-20260101-001
author: agent-a
project: launch
event_at: 2026-01-01T09:00+00:00
---
Ship the beta on Friday.
"""


class ParseHeadTest(unittest.TestCase):
    def test_parse_head(self):
        self.assertEqual(parse_head(VALID)["project"], "launch")

    def test_no_head(self):
        self.assertEqual(parse_head("just a body"), {})

    def test_split_record(self):
        head, body = split_record(VALID)
        self.assertEqual(head["project"], "launch")
        self.assertIn("Ship the beta", body)


class ValidateTest(unittest.TestCase):
    def test_valid_record_passes(self):
        self.assertEqual(validate_text(VALID), [])

    def test_missing_head_rejected(self):
        self.assertTrue(validate_text("just a body"))

    def test_missing_field_rejected(self):
        errors = validate_text(VALID.replace("author: agent-a\n", ""))
        self.assertTrue(any("author" in e for e in errors))

    def test_empty_field_rejected(self):
        errors = validate_text(VALID.replace("project: launch", "project:"))
        self.assertTrue(any("project" in e for e in errors))


    def test_bad_timestamp_rejected(self):
        errors = validate_text(VALID.replace("2026-01-01T09:00+00:00", "last week"))
        self.assertTrue(any("event_at" in e for e in errors))


    def test_secret_value_rejected(self):
        errors = validate_text(VALID + "key sk-abcdefghijklmnopqrst\n")
        self.assertTrue(any("secret" in e for e in errors))

    def test_missing_id_author_project_rejected(self):
        for field in ("id: rec-20260101-001\n", "author: agent-a\n",
                      "project: launch\n"):
            errors = validate_text(VALID.replace(field, ""))
            self.assertTrue(any(field.split(":")[0] in e for e in errors), field)

    def test_empty_body_rejected(self):
        errors = validate_text(VALID.replace("Ship the beta on Friday.\n", ""))
        self.assertTrue(any("body" in e for e in errors))

    def test_examples_are_valid(self):
        examples = os.path.join(os.path.dirname(__file__), "..", "examples")
        for name in os.listdir(examples):
            with open(os.path.join(examples, name), encoding="utf-8") as handle:
                self.assertEqual(validate_text(handle.read()), [], name)


if __name__ == "__main__":
    unittest.main()
