"""Runs every example in a small size, the way a server would, and checks the result against known answers."""
import importlib.util
import json
import math
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def run(folder, result, **size):
    """Runs <folder>/run.py in a copy, so nothing is left behind. Returns the result and the last line of progress."""
    with tempfile.TemporaryDirectory() as tmp:
        shutil.copy(os.path.join(ROOT, folder, "run.py"), tmp)
        subprocess.run([sys.executable, "run.py"], cwd=tmp, env={**os.environ, **size}, check=True, capture_output=True, timeout=120)
        with open(os.path.join(tmp, "results", result)) as f, open(os.path.join(tmp, "progress.txt")) as p:
            return json.load(f), p.read()


class Examples(unittest.TestCase):
    def test_first_script(self):
        result, progress = run(".", "result.json", PIECE="1000")
        n = result["pieces"] * 1000 - 1
        self.assertEqual(int(result["sum_of_squares"]), n * (n + 1) * (2 * n + 1) // 6)
        self.assertEqual(progress, f"{result['pieces']} of {result['pieces']} pieces done\n")

    def test_pi_is_close_and_repeatable(self):
        result, progress = run("pi", "pi.json", POINTS="400000")
        self.assertLess(abs(result["pi_estimate"] - math.pi), 0.02)
        self.assertTrue(progress.startswith("round 20/20"))
        self.assertEqual(run("pi", "pi.json", POINTS="400000")[0]["pi_estimate"], result["pi_estimate"])

    def test_primes_known_answer(self):
        result, _ = run("primes", "primes.json", LIMIT="30000000")
        self.assertIn(1857859, result.values())  # primes below 30 million

    @unittest.skipUnless(importlib.util.find_spec("numpy"), "NumPy is not installed")
    def test_matrix(self):
        result, _ = run("matrix", "matrix.json", SIZE="200")
        self.assertEqual(result["size"], 200)
        self.assertGreater(result["gflops"], 0)


if __name__ == "__main__":
    unittest.main()
