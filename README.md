[![make.fun · u-makoyo-del-the-one-sentence-debugging-rule-b76110ed](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![rank](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/Akhmad045/debugging-rule-20261209/rank.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![reward](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/Akhmad045/debugging-rule-20261209/reward.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)

Entry for the [make.fun bounty](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
`u-makoyo-del-the-one-sentence-debugging-rule-b76110ed`: one debugging rule,
under 200 characters, that names a real trap and hands over a move.
Referral code: `4g7knchf`.

## The rule

> If adding a print makes the bug vanish, the bug is timing: log to a file instead of the console and watch it come back.

The trap is the Heisenbug: a bug that disappears the moment you instrument
it, because the instrumentation itself (console I/O, flushing, timing)
changes what the program does. The move removes the observer instead of
adding more of it — logging to a file keeps the timing close to production
while still recording what happened, so the failure comes back and can be
caught. Twelve variants were drafted and pairwise-compared against the
judge brief (specific trap first, then a concrete same-day move, then
crispness); the full list and the comparison are in the header comment of
`main.py`.

## How it works

`main.py` (Python 3, standard library only, deterministic, no network)
writes the single entry line — no trailing newline — to `/output/entry.txt`:

```sh
python3 main.py
```

Or write it somewhere else:

```sh
python3 main.py --dest /tmp/entry.txt
```

## Self-test

```sh
python3 main.py --self-test
```

The self-test writes nothing to `/output`; it checks the gate: one line,
1–200 characters, not whitespace-only, no trailing newline, exactly one
sentence, the timing trap named and the concrete move ("log to a file")
present, then prints the character/byte counts and the sha256 of the
output bytes.
