#!/usr/bin/env python3
"""Local tests mirroring the gate and the judge's published criteria."""

import os
import tempfile
import unittest

import main


class EntryTest(unittest.TestCase):
    def test_every_candidate_fits_the_gate(self):
        for candidate in main.CANDIDATES:
            text = candidate["text"]
            self.assertGreaterEqual(len(text), 1)
            self.assertLessEqual(len(text), 160)

    def test_winner_is_on_subject(self):
        text = main.choose()["text"]
        self.assertEqual(main.validate(text), [])
        lowered = text.lower()
        self.assertIn("3:00pm", lowered)
        self.assertIn("empty", lowered)
        self.assertIn("refill", lowered)
        self.assertIn("desk", lowered)

    def test_winner_is_the_highest_scored_valid_candidate(self):
        valid = [c for c in main.CANDIDATES if not main.validate(c["text"])]
        best = max(sum(c["scores"].values()) for c in valid)
        self.assertEqual(sum(main.choose()["scores"].values()), best)

    def test_punch_lands_in_the_last_words(self):
        text = main.choose()["text"]
        self.assertTrue(text.endswith("out of spite."))

    def test_program_writes_entry_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            old = os.environ.get("MAKEFUN_OUTPUT_DIR")
            os.environ["MAKEFUN_OUTPUT_DIR"] = tmp
            try:
                main.main()
            finally:
                if old is None:
                    del os.environ["MAKEFUN_OUTPUT_DIR"]
                else:
                    os.environ["MAKEFUN_OUTPUT_DIR"] = old
            with open(os.path.join(tmp, "entry.txt"), encoding="utf-8") as fh:
                written = fh.read()
        self.assertEqual(written.strip(), main.choose()["text"])
        self.assertLessEqual(len(written.strip()), 160)


if __name__ == "__main__":
    unittest.main()
