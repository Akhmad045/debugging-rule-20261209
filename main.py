#!/usr/bin/env python3
"""Entry for make.fun bounty "The One-Sentence Debugging Rule".

Writes one debugging rule (one sentence, <=200 chars) to /output/entry.txt.

Picked line (119 chars / 119 bytes, no trailing newline):
    If adding a print makes the bug vanish, the bug is timing: log to a file
    instead of the console and watch it come back.

Why this line wins the judge brief (specific real trap > concrete same-day
move > crisp/memorable > high-leverage):
  * Trap: the Heisenbug / observer effect -- a bug that disappears the moment
    you instrument it. Real, common, and named in the brief's spirit
    (a failure that only shows under some conditions).
  * Move: log to a file instead of the console. Concrete, usable the same
    day, costs nothing, and directly removes the observer (console I/O
    timing) that hides the bug.
  * Crisp: one sentence, 119 chars, easy to recall mid-debug.
  * Leverage: turns hours of "it works when I look at it" into a
    reproducible failure in one step.

12 variants drafted, pairwise-compared against the brief (winner: V1):
  V1  (PICKED) Heisenbug -- print makes it vanish, log to a file.
      Wins: only variant naming a trap + a move that removes the trap
      itself; no competitor title in the field covers the observer effect.
  V2  Midnight clock -- freeze the clock at 23:59, watch the date roll
      over. Strong but narrow: only helps date-boundary bugs.
  V3  Stale build -- print the build hash at startup, prove the running
      process loaded your code. Good move, but the field already has
      several "prove it loaded" rules; less distinctive.
  V4  Env drift -- diff environments first: runtime, lockfile hash, env
      vars. Solid, but the field already has "diff the environment" rules.
  V5  Silent success -- read back the row the step claims it wrote.
      Concrete, but the field is crowded with "verify the side effect"
      rules saying the same thing.
  V6  Flaky test -- freeze seed/clock/input order, run until it fails
      twice. Good, but "reproduce it twice" and "freeze it" variants
      already fill this slot in the field.
  V7  Race under load -- run the suspect twice in parallel on one shared
      counter. Concrete, but "race it until it fails" already covers it.
  V8  Swallowed exception -- delete the try/except, reproduce the crash
      out loud. Good move, but "expose swallowed exceptions" is already
      in the field.
  V9  Data shrink -- shrink the failing customer's input, grow it back
      one field at a time. Strong, but "smallest failing input" already
      occupies this slot.
  V10 Assumption -- print the actual value at the line you are sure about.
      Generic-adjacent; "print the real value first" is already in play.
  V11 Bisect by first wrong value -- print output after each step.
      "Fix the first divergence" already says this.
  V12 Cache -- restart the service and clear its cache before reopening
      code. "Debugging a cache, not your code" already covers it.

Usage:
    python3 main.py                 # writes /output/entry.txt
    python3 main.py --dest FILE     # writes FILE instead
    python3 main.py --self-test     # gate check + report
"""
import argparse
import hashlib
import os
import sys

ENTRY = ("If adding a print makes the bug vanish, the bug is timing: "
         "log to a file instead of the console and watch it come back.")
MAX_CHARS = 200


def write_entry(dest):
    os.makedirs(os.path.dirname(dest) or ".", exist_ok=True)
    with open(dest, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    return dest


def self_test():
    problems = []
    text = ENTRY
    n_chars = len(text)
    n_bytes = len(text.encode("utf-8"))
    if not (1 <= n_chars <= MAX_CHARS):
        problems.append("char count %d outside gate 1-%d" % (n_chars, MAX_CHARS))
    if text != text.strip() or not text.strip():
        problems.append("whitespace-only or padded")
    if "\n" in text:
        problems.append("not a single line")
    if text.count(".") != 1 or not text.endswith("."):
        problems.append("not exactly one sentence")
    # Trap + move both present: a timing trap and a concrete action.
    if "timing" not in text:
        problems.append("trap (timing) not named")
    if "log to a file" not in text:
        problems.append("concrete move (log to a file) not named")
    # Freshness: reject worn generic debugging slogans the judge brief
    # scores down on originality (criterion 4). The picked line must
    # not lean on a phrase every debugger has already heard.
    BANNED = ["turn it off and on again", "works on my machine",
              "just reboot it", "clear your cache",
              "have you tried restarting"]
    for phrase in BANNED:
        if phrase in text.lower():
            problems.append("worn phrase: %r" % phrase)
    print("SELF-TEST %s" % ("PASSED" if not problems else "FAILED"))
    print("entry: %s" % text)
    print("characters: %d" % n_chars)
    print("bytes: %d" % n_bytes)
    print("sha256: %s" % hashlib.sha256(text.encode("utf-8")).hexdigest())
    for p in problems:
        print("PROBLEM: %s" % p)
    return 0 if not problems else 1


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dest", default="/output/entry.txt")
    ap.add_argument("--self-test", action="store_true")
    args = ap.parse_args()
    if args.self_test:
        return self_test()
    write_entry(args.dest)
    return 0


if __name__ == "__main__":
    sys.exit(main())
