"""Predicted outputs for the interactive lab examples. Run with python -m unittest."""

import subprocess
import sys
import unittest
from pathlib import Path


class BackupTests(unittest.TestCase):
    def run_case(self, entries, size, seconds, copies, leftover, message):
        result = subprocess.run(
            [sys.executable, str(Path(__file__).with_name("backup_estimator.py"))],
            input="\n".join(entries.split()) + "\n",
            capture_output=True, text=True, check=True, timeout=5
        )
        for expected in [
            f"Total size: {size:.2f} MB",
            f"Estimated time for one backup: {seconds:.2f} seconds",
            f"Complete copies that fit: {copies}\n",
            f"Free space after all complete copies: {leftover:.2f} MB",
            message,
        ]:
            self.assertIn(expected, result.stdout)
        return result.stdout

    def test_two_copies(self):
        self.run_case("3 100 150 250 1 20", 500, 200, 2, 24, "after backup: 524.00 MB")

    def test_retry_negative_size(self):
        output = self.run_case("2 -5 64 96 0.25 8", 160, 160, 1, 96, "Backup fits.")
        self.assertEqual(output.count("Size of file 1"), 2)

    def test_insufficient_space(self):
        self.run_case("1 600 0.5 40", 600, 120, 0, 512, "Extra space needed: 88.00 MB")

    def test_exact_fit(self):
        self.run_case("2 0.1 1023.9 1 32", 1024, 256, 1, 0, "Backup fits.")

    def test_retry_all_fields(self):
        output = self.run_case("0 1.5 1 abc 0 128 NaN 1 -8 0 16",
                               128, 64, 8, 0, "Backup fits.")
        self.assertEqual(output.count("Enter a positive whole number."), 2)
        self.assertEqual(output.count("Enter a number greater than zero."), 5)


if __name__ == "__main__":
    unittest.main()
