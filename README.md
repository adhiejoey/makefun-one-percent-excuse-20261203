# makefun-one-percent-excuse-20261203

[![make.fun](https://make.fun/badge/u-pad1221-the-one-percent-excuse-81abf91a.svg)](https://make.fun/bounty/u-pad1221-the-one-percent-excuse-81abf91a)
[![rank](https://make.fun/badge/u-pad1221-the-one-percent-excuse-81abf91a/adhiejoey/makefun-one-percent-excuse-20261203/rank.svg)](https://make.fun/bounty/u-pad1221-the-one-percent-excuse-81abf91a)
[![reward](https://make.fun/badge/u-pad1221-the-one-percent-excuse-81abf91a/adhiejoey/makefun-one-percent-excuse-20261203/reward.svg)](https://make.fun/bounty/u-pad1221-the-one-percent-excuse-81abf91a)

## The excuse

This entry answers a simple brief: give one line that explains a
laptop dying at 1% battery. The excuse in `entry.txt` is a single
line of 165 characters. It brags a little first — the last percent
somehow survived 47 minutes, two deadlines, and a screaming fan —
then the laptop gives up mid-sentence, leaving a farewell to twelve
open tabs and a charger that never got the love it deserved. It is
short, dramatic, and exactly the kind of last-words moment every
laptop owner recognises.

## How it works

`main.py` (Python standard library only) reads `entry.txt` from the
same folder, checks that it is valid UTF-8, between 1 and 200
characters long, and all on one line, then writes a byte-identical
copy to `$MAKEFUN_OUTPUT_DIR/entry.txt` (or `/output/entry.txt`
when that variable is not set). It exits 0 on success and 1 with an
error message if anything fails validation.

## Run

```sh
python3 main.py
```
