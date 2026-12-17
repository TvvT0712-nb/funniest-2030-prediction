"""Tests for the 2030 one-line prediction entry."""

import tempfile
import unittest
from pathlib import Path

import main


class EntryLineTests(unittest.TestCase):
    def test_line_fits_the_gate(self):
        self.assertTrue(1 <= len(main.LINE) <= 160)
        self.assertTrue(main.LINE.strip())

    def test_line_is_a_single_line(self):
        self.assertNotIn("\n", main.LINE)
        self.assertNotIn("\r", main.LINE)

    def test_line_is_on_subject(self):
        self.assertIn("2030", main.LINE)

    def test_every_candidate_fits_the_gate(self):
        for candidate in main.CANDIDATES:
            self.assertTrue(1 <= len(candidate.text) <= 160, candidate.text)
            self.assertNotIn("\n", candidate.text)
            self.assertIn("2030", candidate.text)

    def test_winner_is_the_highest_scored_candidate(self):
        best = max(main.CANDIDATES, key=main.score)
        self.assertEqual(main.LINE, best.text)

    def test_winner_beats_every_runner_up_outright(self):
        ranked = sorted(main.CANDIDATES, key=main.score, reverse=True)
        self.assertGreater(main.score(ranked[0]), main.score(ranked[1]))

    def test_write_entry_creates_parents_and_writes_utf8(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "nested" / "entry.txt"
            main.write_entry(target)
            self.assertEqual(target.read_text(encoding="utf-8"), main.LINE)

    def test_write_entry_is_deterministic(self):
        with tempfile.TemporaryDirectory() as tmp:
            first = Path(tmp) / "a.txt"
            second = Path(tmp) / "b.txt"
            main.write_entry(first)
            main.write_entry(second)
            self.assertEqual(first.read_bytes(), second.read_bytes())


if __name__ == "__main__":
    unittest.main()
