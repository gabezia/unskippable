#!/usr/bin/env python3
"""Check that this copy of the skill is complete and working. No network. Leaves nothing behind.

  selftest.py          exit code 0 when everything works, 1 when something doesn't
"""
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BAD = "I hope this email finds you well! We leverage world-class solutions to unlock your potential.\n"
GOOD = "hey can you venmo me the $240 from the airbnb today? i need it for rent\n"


def run(script, *args, library=None):
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", PYTHONIOENCODING="utf-8")
    if library:
        env["UNSKIPPABLE_LIBRARY"] = str(library)
    p = subprocess.run([sys.executable, str(ROOT / "scripts" / script), *args], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, env=env, timeout=60)
    return p.returncode, p.stdout.decode("utf-8", "replace")


def files():
    """Every file the instructions point to is here."""
    missing = set()
    for doc in [ROOT / "SKILL.md", *(ROOT / "reference").glob("*.md")]:
        text = doc.read_text(encoding="utf-8")
        for link in re.findall(r"\]\(([\w./-]+\.md)\)", text):
            if link != "url" and not (doc.parent / link).exists():
                missing.add(link)
        for script in re.findall(r"scripts/([\w/.-]+\.(?:py|jsonl|json))", text):
            if not (ROOT / "scripts" / script).exists():
                missing.add("scripts/" + script)
    for data in ("angles.json", "proven.jsonl"):
        if not (ROOT / "scripts" / "data" / data).exists():
            missing.add("scripts/data/" + data)
    return not missing, "all there" if not missing else "missing " + ", ".join(sorted(missing))


def checker(tmp):
    bad, good = tmp / "bad.md", tmp / "good.md"
    bad.write_text(BAD, encoding="utf-8")
    good.write_text(GOOD, encoding="utf-8")
    b, bt = run("check.py", "--type", "message", str(bad))
    g, gt = run("check.py", "--type", "message", str(good))
    if b == 2 and "ai-opener" in bt and g == 0:
        return True, "catches bad writing, passes good writing"
    return False, f"wrong answers (bad writing: {b}, good writing: {g})"


def library():
    a, at = run("proven.py", "--type", "email", "--find", "reminder")
    d, dt = run("deal.py")
    ok = a == 0 and "Take:" in at and d == 0 and "OUTSIDE FORM" in dt
    return ok, "opens and searches" if ok else "could not be read"


def saving(tmp):
    lib, f = tmp / "library", tmp / "good.md"
    f.write_text(GOOD, encoding="utf-8")
    a, _ = run("refs.py", "add", "--kind", "mine", "--situation", "favor", "--why", "test", str(f), library=lib)
    b, bt = run("refs.py", "find", "--situation", "favor", library=lib)
    home = Path(os.environ.get("UNSKIPPABLE_LIBRARY") or Path.home() / ".claude" / "unskippable")
    while not home.exists() and home != home.parent:
        home = home.parent
    ok = a == 0 and b == 0 and "venmo" in bt and os.access(home, os.W_OK)
    return ok, "can save on this computer" if ok else "can't save here"


def main():
    failed = 0
    with tempfile.TemporaryDirectory() as t:
        tmp = Path(t)
        for name, test in (("Files", files), ("Checker", lambda: checker(tmp)), ("Library", library), ("Saving", lambda: saving(tmp))):
            try:
                ok, note = test()
            except Exception as e:  # a broken part must be reported, not crash the rest
                ok, note = False, f"{type(e).__name__}: {e}"
            failed += not ok
            print(f"{'OK  ' if ok else 'FAIL'}  {name}: {note}")
    print("Everything works." if not failed else f"{failed} of 4 need attention.")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
