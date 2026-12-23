"""Estimate pi by throwing random points at a square, on every core of the server.

Writes results/pi.json and keeps one line of progress in progress.txt (the panel shows it).
No packages needed: plain Python 3. Fixed seeds: the same POINTS on the same number of cores give the same result.
Run it twice and compare.
Set POINTS to change the amount of work (default: 20 million points per core).
"""
import json
import multiprocessing as mp
import os
import random
import time

ROUNDS = 20


def count_inside(job):
    seed, points = job
    rnd = random.Random(seed)
    inside = 0
    for _ in range(points):
        x, y = rnd.random(), rnd.random()
        if x * x + y * y <= 1.0:
            inside += 1
    return inside


def main():
    cores = os.cpu_count() or 1
    total = int(os.environ.get("POINTS", 20_000_000 * cores))
    per_job = max(1, total // (ROUNDS * cores))
    os.makedirs("results", exist_ok=True)
    started = time.time()
    inside = done = 0
    with mp.Pool(cores) as pool:
        for r in range(ROUNDS):
            inside += sum(pool.map(count_inside, [(r * cores + k, per_job) for k in range(cores)]))
            done += per_job * cores
            with open("progress.txt", "w") as f:
                f.write(f"round {r + 1}/{ROUNDS}, pi about {4 * inside / done:.6f}\n")
    result = {"pi_estimate": 4 * inside / done, "points": done, "cores": cores, "seconds": round(time.time() - started, 1)}
    with open("results/pi.json", "w") as f:
        json.dump(result, f, indent=2)
    print(json.dumps(result))


if __name__ == "__main__":
    main()
