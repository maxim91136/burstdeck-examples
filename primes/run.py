"""Count the prime numbers below a limit, split across every core (segmented sieve of Eratosthenes).

Writes results/primes.json and one line of progress in progress.txt.
No packages needed: plain Python 3. Set LIMIT to change the work (default: 2 billion).
Known answer for checking: there are 98,222,287 primes below 2,000,000,000.
"""
import json
import math
import multiprocessing as mp
import os
import time

SEGMENT = 10_000_000


def base_primes(n):
    sieve = bytearray([1]) * (n + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, math.isqrt(n) + 1):
        if sieve[i]:
            sieve[i * i :: i] = bytearray(len(range(i * i, n + 1, i)))
    return [i for i in range(n + 1) if sieve[i]]


def count_segment(job):
    low, high, small = job
    seg = bytearray([1]) * (high - low)
    for p in small:
        start = max(p * p, (low + p - 1) // p * p)
        if start >= high:
            continue
        seg[start - low :: p] = bytearray(len(range(start, high, p)))
    if low < 2:
        seg[0 : 2 - low] = bytearray(2 - low)
    return seg.count(1)


def main():
    limit = int(os.environ.get("LIMIT", 2_000_000_000))
    cores = os.cpu_count() or 1
    os.makedirs("results", exist_ok=True)
    started = time.time()
    small = base_primes(math.isqrt(limit) + 1)
    jobs = [(lo, min(lo + SEGMENT, limit), small) for lo in range(0, limit, SEGMENT)]
    total = 0
    with mp.Pool(cores) as pool:
        for i, n in enumerate(pool.imap(count_segment, jobs, chunksize=1), 1):
            total += n
            if i % cores == 0 or i == len(jobs):
                with open("progress.txt", "w") as f:
                    f.write(f"{i}/{len(jobs)} segments, {total:,} primes so far\n")
    result = {"limit": limit, "primes_below_limit": total, "cores": cores, "seconds": round(time.time() - started, 1)}
    with open("results/primes.json", "w") as f:
        json.dump(result, f, indent=2)
    print(json.dumps(result))


if __name__ == "__main__":
    main()
