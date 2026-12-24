#!/usr/bin/env python3
"""Deal an angle: one position from the writer's own list of seven, plus two outside forms.

Chance does the choosing so repeated work does not settle on the same favourite.
Usage: deal.py [--register plain|bolder] [--reroll] [--seed N]
"""
import argparse
import json
import random
from pathlib import Path


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--register", choices=["plain", "bolder"], default="plain",
                    help="plain mixes one familiar and one strange form; bolder deals two strange ones")
    ap.add_argument("--reroll", action="store_true", help="deal a fresh hand (every run is fresh)")
    ap.add_argument("--seed", type=int, help="repeat a hand")
    a = ap.parse_args()
    rng = random.Random(a.seed)
    forms = json.loads((Path(__file__).parent / "data" / "angles.json").read_text(encoding="utf-8"))
    bold = [f for f in forms if f["register"] == "bolder"]
    plain = [f for f in forms if f["register"] == "plain"]
    hand = rng.sample(bold, 2) if a.register == "bolder" else [rng.choice(plain), rng.choice(bold)]
    # Position 1 is left out: it is the writer's default and already gets its own slot.
    print(f"YOUR LIST: build angle #{rng.randint(2, 7)} of your seven.")
    for f in hand:
        print(f"\nOUTSIDE FORM: {f['id']} ({f['register']})\n  {f['form']}\n  Needs: {f['needs']}")


if __name__ == "__main__":
    main()
