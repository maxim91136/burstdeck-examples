"""Measure how fast the server multiplies large matrices with NumPy (uses every core).

Shows how a recipe installs packages first: requirements.txt is installed in the setup step.
Writes results/matrix.json and one line of progress in progress.txt. Set SIZE to change the work.
"""
import json
import os
import time

import numpy as np

REPEATS = 10


def main():
    n = int(os.environ.get("SIZE", 8000))
    rng = np.random.default_rng(1)
    a = rng.random((n, n))
    b = rng.random((n, n))
    os.makedirs("results", exist_ok=True)
    times = []
    for i in range(REPEATS):
        t = time.perf_counter()
        c = a @ b
        times.append(time.perf_counter() - t)
        with open("progress.txt", "w") as f:
            f.write(f"{i + 1}/{REPEATS} multiplications, best {2 * n**3 / min(times) / 1e9:.1f} GFLOP/s\n")
    result = {
        "size": n, "repeats": REPEATS, "best_seconds": round(min(times), 3),
        "gflops": round(2 * n**3 / min(times) / 1e9, 1), "cores": os.cpu_count(),
        "checksum": float(c[0, 0]), "numpy": np.__version__,
    }
    with open("results/matrix.json", "w") as f:
        json.dump(result, f, indent=2)
    print(json.dumps(result))


if __name__ == "__main__":
    main()
