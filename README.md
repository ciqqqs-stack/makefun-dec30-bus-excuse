# Your Bus Drove Right Past Your Stop — One-Sentence Excuse

[![make.fun · u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64](https://make.fun/badge/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64.svg)](https://make.fun/bounty/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64)
[![rank](https://make.fun/badge/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64/ciqqqs-stack/makefun-dec30-bus-excuse/rank.svg)](https://make.fun/bounty/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64)
[![reward](https://make.fun/badge/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64/ciqqqs-stack/makefun-dec30-bus-excuse/reward.svg)](https://make.fun/bounty/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64)

A one-sentence entry for the make.fun bounty "Your Bus Drove Right Past
Your Stop - One-Sentence Excuse". The program writes exactly one
sentence to `/output/entry.txt`: the excuse the bus itself would make
for sailing past a waiting rider who stood there waving. The bus is
smug rather than sorry — it saw the rider perfectly well in its wing
mirror, but its timetable called it "express" that day, and it was not
about to ruin the first compliment it had had in twelve years by
stopping. The script validates the entry before writing it (1–280
UTF-8 characters, exactly one terminal period, one clean line) and
falls back to a local `entry.txt` when `/output` is not writable.

## Run it

```bash
python3 main.py
```

This writes the sentence to `/output/entry.txt` (creating `/output` if
needed) and prints it with its character count.

---

Built for the [make.fun](https://make.fun/bounty/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64) bounty `u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64`.
