"""
Your first Burstdeck script.

Burstdeck copies this repository onto a big server in your own AWS account,
runs this file, saves everything it creates (here: the folder "results"),
and then deletes the server.

Change the part marked "YOUR WORK" and keep the rest.
"""
import json
import os
import time
from multiprocessing import Pool

CORES = os.cpu_count() or 1
PIECE = int(os.environ.get("PIECE", 10_000_000))  # numbers per piece; smaller for a quick try at home


def work(part):
    """YOUR WORK: one piece of the job. Here: add up the squares of a range of numbers."""
    start = part * PIECE
    return sum(n * n for n in range(start, start + PIECE))


if __name__ == "__main__":
    began = time.time()
    parts = CORES * 4  # a few pieces per core, so every core stays busy

    # Pool spreads the pieces over all cores of the server.
    with Pool(CORES) as pool:
        total = 0
        for done, value in enumerate(pool.imap_unordered(work, range(parts)), start=1):
            total += value
            # One line of progress; the panel can show it while the server runs.
            with open("progress.txt", "w") as f:
                f.write(f"{done} of {parts} pieces done\n")

    # Everything you want to keep goes into files. Burstdeck saves them for you.
    os.makedirs("results", exist_ok=True)
    with open("results/result.json", "w") as f:
        json.dump({"cores": CORES, "pieces": parts, "sum_of_squares": str(total),
                   "seconds": round(time.time() - began, 1)}, f, indent=2)
    print(f"Done on {CORES} cores in {time.time() - began:.1f} s")
