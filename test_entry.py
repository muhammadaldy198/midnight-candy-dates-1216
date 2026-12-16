import os
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from main import ENTRY


class EntryTest(unittest.TestCase):
    def test_gate_and_rubric(self):
        self.assertTrue(1 <= len(ENTRY) <= 600)
        self.assertTrue(ENTRY.strip())
        # C1 exactly three named ingredients, no fourth sneaking in.
        for word in ("dates", "peanut butter", "salt"):
            self.assertIn(word, ENTRY.lower())
        for banned in ("oil", "sugar", "cinnamon", "chocolate", "honey",
                       "milk", "flour", "egg", "cheese"):
            self.assertNotIn(banned, ENTRY.lower())
        # Locked proportions + QC ladder (formula winner structure).
        for token in ("120g", "32g", "20 seconds", "Dry dates?",
                      "Runny peanut butter?", "Table salt instead?"):
            self.assertIn(token, ENTRY)

    def test_grader_sim(self):
        repo = os.path.dirname(os.path.abspath(__file__))
        with tempfile.TemporaryDirectory() as out:
            env = dict(os.environ, MAKEFUN_OUTPUT_DIR=out)
            r = subprocess.run(
                [sys.executable, "-P", "-s", os.path.join(repo, "main.py")],
                cwd="/", env=env, capture_output=True, text=True, timeout=60)
            self.assertEqual(r.returncode, 0, r.stderr)
            text = open(os.path.join(out, "entry.txt"),
                        encoding="utf-8").read()
            self.assertEqual(text, ENTRY)
            self.assertTrue(1 <= len(text) <= 600)


if __name__ == "__main__":
    unittest.main()
