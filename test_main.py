"""Tests for the one-line excuse entry."""

import os
import tempfile
import unittest
from unittest import mock

import main


class ExcuseLineTest(unittest.TestCase):
    def test_line_is_one_line_within_limit(self):
        self.assertNotIn("\n", main.LINE)
        self.assertGreater(len(main.LINE), 0)
        self.assertLessEqual(len(main.LINE), 160)

    def test_validate_rejects_multiline_and_overlong(self):
        with self.assertRaises(ValueError):
            main.validate_line("two\nlines")
        with self.assertRaises(ValueError):
            main.validate_line("x" * 161)
        self.assertEqual(main.validate_line(main.LINE), main.LINE)

    def test_main_writes_entry_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            with mock.patch.dict(os.environ, {"MAKEFUN_OUTPUT_DIR": tmp}):
                main.main()
            with open(os.path.join(tmp, "entry.txt"), encoding="utf-8") as fh:
                written = fh.read()
        self.assertEqual(written, main.LINE + "\n")


if __name__ == "__main__":
    unittest.main()
