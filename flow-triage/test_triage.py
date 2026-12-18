import unittest
from triage import analyse


def run(seconds):
    return list(analyse(dict(src="192.0.2.1", dst="198.51.100.8",
        time=f"2026-01-01T00:00:{s:02}+00:00") for s in seconds))


class Tests(unittest.TestCase):
    def test_unsorted_boundary(self):
        self.assertEqual(len(run([30, 9, 19, 0])), 1)

    def test_duplicate_cannot_supply_fourth_start(self):
        self.assertEqual(run([0, 10, 20, 20]), [])

    def test_irregular(self):
        self.assertEqual(run([0, 10, 20, 33]), [])

    def test_bad_address(self):
        with self.assertRaisesRegex(ValueError, "line 2"):
            list(analyse([dict(src="invalid", dst="192.0.2.2")]))
