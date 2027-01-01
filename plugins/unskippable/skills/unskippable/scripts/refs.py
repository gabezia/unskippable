#!/usr/bin/env python3
"""The user's own reference library. Private, stored outside the skill in ~/.claude/unskippable (or $UNSKIPPABLE_LIBRARY).

  refs.py add --kind mine --situation favor --reader stranger --medium email --why "..." [--result "..."] FILE   (or - for standard input)
  refs.py find --situation favor --reader stranger --medium email [--find WORDS] [--n 2]
  refs.py list | gaps | remove ID
"""
import argparse
import datetime as dt
import hashlib
import json
import os
import re
import sys
from pathlib import Path

KINDS = {"mine": "how the user writes", "worked": "got a result", "admire": "a move to borrow", "avoid": "never do this"}
EVERYDAY = ["favor", "reply", "follow-up", "pitch", "no", "apology", "disagreement", "thanks", "update", "post"]
SCREEN = {   # on-screen jobs, and the words that count as one in a reference's situation or medium
    "button": "button link", "page section": "page section headline", "app text": "app error empty notification form", "video script": "narration script voiceover",
    "video text": "overlay onscreen endcard", "slides": "slide slides deck", "listing": "listing store product", "description": "description tagline",
    "bio": "bio", "instructions": "instructions steps faq", "ad": "ad caption"}


def home():
    return Path(os.environ.get("UNSKIPPABLE_LIBRARY") or Path.home() / ".claude" / "unskippable")


def load():
    f = home() / "refs.jsonl"
    return [json.loads(l) for l in f.read_text(encoding="utf-8").splitlines() if l.strip()] if f.exists() else []


def save(rows):
    home().mkdir(parents=True, exist_ok=True)
    tmp = home() / "refs.tmp"
    tmp.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows), encoding="utf-8")
    tmp.replace(home() / "refs.jsonl")


def words(t):
    return set(re.findall(r"[a-z]{3,}", str(t).lower()))


def score(r, situation=None, reader=None, medium=None, find=None):
    """For the user's own writing, who it's to matters most. For everything else, the situation does."""
    near = lambda a, b: bool(a and b and words(a) & words(b))
    who, what = (3, 2) if r["kind"] == "mine" else (1, 4)
    s = what * near(r["situation"], situation) + who * near(r["reader"], reader) + near(r["medium"], medium)
    return s + 0.2 * len(words(find or "") & words(" ".join((r["text"], r["why"], r["situation"]))))


def find(rows, n=2, **want):
    out = []
    for kind in KINDS:
        ranked = sorted((r for r in rows if r["kind"] == kind), key=lambda r: -score(r, **want))
        # the user's own voice is worth showing even when nothing matches closely
        out += [r for r in ranked if kind == "mine" or score(r, **want) > 0][: n + (kind == "mine")]
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="do", required=True)
    a = sub.add_parser("add")
    a.add_argument("--kind", choices=KINDS, required=True)
    a.add_argument("--situation", required=True)
    a.add_argument("--reader", default="")
    a.add_argument("--medium", default="")
    a.add_argument("--why", required=True)
    a.add_argument("--result", default="")
    a.add_argument("--source", default="")
    a.add_argument("file")
    f = sub.add_parser("find")
    for x in ("--situation", "--reader", "--medium", "--find"):
        f.add_argument(x)
    f.add_argument("--n", type=int, default=2)
    sub.add_parser("list")
    sub.add_parser("gaps")
    sub.add_parser("remove").add_argument("id")
    o = ap.parse_args()
    rows = load()

    if o.do == "add":
        try:
            text = (sys.stdin.read() if o.file == "-" else Path(o.file).read_text(encoding="utf-8")).strip()
        except (OSError, UnicodeDecodeError) as e:
            print(f"refs.py: {e}", file=sys.stderr)
            return 1
        if not text:
            print("refs.py: nothing to save", file=sys.stderr)
            return 1
        key = hashlib.sha1(" ".join(text.lower().split()).encode()).hexdigest()[:8]
        if any(r["id"] == key for r in rows):
            print(f"Already saved as {key}.")
            return 0
        rows.append({"id": key, "added": dt.date.today().isoformat(), "kind": o.kind, "situation": o.situation, "reader": o.reader,
                     "medium": o.medium, "why": o.why, "result": o.result, "source": o.source, "text": text})
        save(rows)
        print(f"Saved {key} ({o.kind}, {o.situation}). {len(rows)} in the library.")
    elif o.do == "find":
        voice = home() / "voice.md"
        if voice.exists():
            print("VOICE NOTES\n" + voice.read_text(encoding="utf-8").strip() + "\n")
        hits = find(rows, o.n, situation=o.situation, reader=o.reader, medium=o.medium, find=o.find)
        for r in hits:
            tags = ", ".join(x for x in (r["situation"], r["reader"], r["medium"]) if x)
            print(f"[{r['kind'].upper()}: {KINDS[r['kind']]}] {r['id']} ({tags})\n  Why it's here: {r['why']}" + (f"\n  Result: {r['result']}" if r["result"] else ""))
            print("  ---\n  " + r["text"].replace("\n", "\n  ") + "\n")
        if not hits:
            print("No saved references yet for this.")
    elif o.do == "list":
        for r in rows:
            print(f"{r['id']}  {r['kind']:7} {r['situation']:14} {r['reader']:14} {r['medium']:8} {r['why'][:70]}")
        print(f"{len(rows)} saved")
    elif o.do == "gaps":
        mine = [r for r in rows if r["kind"] == "mine"]
        have = [s for s in EVERYDAY if any(words(s) & words(r["situation"]) or s == r["situation"] for r in mine)]
        print(f"The user's own writing: {len(mine)} saved.")
        print("Covered: " + (", ".join(have) or "none"))
        print("Missing: " + (", ".join(s for s in EVERYDAY if s not in have) or "none"))
        judged = {k: sum(bool(words(v) & words(r["situation"] + " " + r["medium"])) for r in rows) for k, v in SCREEN.items()}
        print("Screen jobs with a saved verdict: " + (", ".join(f"{k} {n}" for k, n in judged.items() if n) or "none"))
        print("Screen jobs with nothing saved: " + (", ".join(k for k, n in judged.items() if not n) or "none"))
    elif o.do == "remove":
        left = [r for r in rows if r["id"] != o.id]
        if len(left) == len(rows):
            print(f"No reference called {o.id}.")
            return 1
        save(left)
        print(f"Removed {o.id}.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
