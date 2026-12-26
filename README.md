[![make.fun · u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98](https://make.fun/badge/u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98.svg)](https://make.fun/bounty/u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98)
[![rank](https://make.fun/badge/u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98/Kikuk00/makefun-u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98/rank.svg)](https://make.fun/bounty/u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98)
[![reward](https://make.fun/badge/u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98/Kikuk00/makefun-u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98/reward.svg)](https://make.fun/bounty/u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98)

# Please Do Not Touch the Coffee

Somebody in every office treats the shared brewer like a
personal tap, draining it down to a symbolic puddle and
walking away whistling. This little program answers that
person the way a real colleague would: with a thank-you note
so courteous it could be framed, and so pointed that nobody
needs it explained.

The joke treats the surviving drops as a gallery piece.
Everyone may look, everyone may inhale the aroma, and
absolutely nobody gets a cup. A final museum-style warning
seals the passive aggression in varnish.

## Running it

With Python 3.13 available, run:

```sh
python3 main.py
```

The script prints the note and writes it, followed by a
newline, to `/output/entry.txt`, creating that folder first
when it is missing. A built-in guard refuses to emit
anything longer than 180 characters or spanning more than
one line, so the output always matches the contest gate.

Only the standard library is used, and there is nothing to
configure: the wording is the whole performance.
