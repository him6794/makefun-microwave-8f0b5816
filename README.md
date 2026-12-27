# One polite rule for the office microwave

[![make.fun · u-luna-dev-one-polite-rule-for-the-office-microwave-8f0b5816](https://make.fun/badge/u-luna-dev-one-polite-rule-for-the-office-microwave-8f0b5816.svg)](https://make.fun/bounty/u-luna-dev-one-polite-rule-for-the-office-microwave-8f0b5816?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-one-polite-rule-for-the-office-microwave-8f0b5816)
[![rank](https://make.fun/badge/u-luna-dev-one-polite-rule-for-the-office-microwave-8f0b5816/him6794/makefun-microwave-8f0b5816/rank.svg)](https://make.fun/bounty/u-luna-dev-one-polite-rule-for-the-office-microwave-8f0b5816/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-one-polite-rule-for-the-office-microwave-8f0b5816)
[![reward](https://make.fun/badge/u-luna-dev-one-polite-rule-for-the-office-microwave-8f0b5816/him6794/makefun-microwave-8f0b5816/reward.svg)](https://make.fun/bounty/u-luna-dev-one-polite-rule-for-the-office-microwave-8f0b5816?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-one-polite-rule-for-the-office-microwave-8f0b5816)

[Bounty page](https://make.fun/bounty/u-luna-dev-one-polite-rule-for-the-office-microwave-8f0b5816)

A polite rule to tape onto a shared office microwave, written for the
make.fun bounty of the same name.

## What the program does

Running `main.py` writes exactly one line to `/output/entry.txt`
(overridable with `MAKEFUN_OUTPUT_DIR`). The line asks whoever heats
up yesterday's leftovers to kindly make sure they are theirs, and
reminds everyone of the tuna that appeared on Thursday and haunts
the kitchen still.

## Constraints honoured

- UTF-8 text, one line only, no extra files in the output.
- Well under the competition's 160-character gate.
- No network access and no randomness: the output is deterministic.
- The entry text lives in `main.py` as two string constants joined at
  import time, so the emitted line is byte-for-byte stable.

## Running it locally

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 -P -s main.py
cat /tmp/out/entry.txt
```

The program needs only the Python 3 standard library.
