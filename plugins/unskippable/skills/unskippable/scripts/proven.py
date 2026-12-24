#!/usr/bin/env python3
"""Show a few proven pieces of copy to borrow the mechanism from.

Usage: proven.py [--type hook|email|offer|ad|letter|page] [--find WORDS] [--n 6] [--seed N] [--count]
--find ranks by words in common; without it the pick is random, so repeated work sees different pieces.
"""
import argparse
import collections
import json
import random
import re
from pathlib import Path

DATA = Path(__file__).parent / "data" / "proven.jsonl"
STRENGTH = {"test": 0, "longrun": 1, "result": 2}
TRUST = {"solid": 0, "fair": 1, "weak": 2, "warning": 3}


def load(path=DATA):
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def words(text):
    return set(re.findall(r"[a-z]{3,}", text.lower()))


def pick(rows, kind=None, find=None, n=6, seed=None):
    rows = [r for r in rows if kind in (None, r["type"])]
    random.Random(seed).shuffle(rows)
    if find:
        want = words(find)
        score = lambda r: len(want & words(" ".join(str(r.get(k, "")) for k in ("subtype", "name", "what_it_did", "lesson"))))
        rows = sorted((r for r in rows if score(r)), key=lambda r: (-score(r), TRUST[r["strength"]]))
    return rows[:n]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--type", choices=["hook", "email", "offer", "ad", "letter", "page"])
    ap.add_argument("--find", help="words from the brief")
    ap.add_argument("--n", type=int, default=6)
    ap.add_argument("--seed", type=int)
    ap.add_argument("--count", action="store_true")
    a = ap.parse_args()
    rows = load()
    if a.count:
        for (t, e), c in sorted(collections.Counter((r["type"], r["strength"]) for r in rows).items()):
            print(f"{t:7} {e:8} {c}")
        print(f"total {len(rows)}")
        return
    hits = pick(rows, a.type, a.find, a.n, a.seed)
    if not hits:
        hits = pick(rows, None, a.find, a.n, a.seed) or pick(rows, a.type, None, a.n, a.seed)
        print("Nothing of that kind matched, so these are the closest from the whole library.\n")
    for r in hits:
        print(f"{r['name']} ({r['year']}) [{r['type']}, {r['strength']}]\n  Did: {r['what_it_did']}\n  Result: {r['result']} (per {r['claimed_by']})\n  Take: {r['lesson']}\n")


if __name__ == "__main__":
    main()
