# The Blanket Never Agreed

[![make.fun competition](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-text-from-your-58430a31.svg)](https://make.fun/c/u-tidy-panda-32-the-funniest-one-line-text-from-your-58430a31)
[![rank](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-text-from-your-58430a31/pasukangaming/alarm-snooze-text-20261220/rank.svg)](https://make.fun/c/u-tidy-panda-32-the-funniest-one-line-text-from-your-58430a31)
[![reward](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-text-from-your-58430a31/pasukangaming/alarm-snooze-text-20261220/reward.svg)](https://make.fun/c/u-tidy-panda-32-the-funniest-one-line-text-from-your-58430a31)

An entry for [The Funniest One-Line Text From Your Alarm Clock After the Fifth Snooze](https://make.fun/c/u-tidy-panda-32-the-funniest-one-line-text-from-your-58430a31) on make.fun: a single line of 1–139 characters, written to `/output/entry.txt`.

Four snoozes the clock tolerates. On the fifth it gives up ringing and starts covering for its owner — telling the 9 a.m. meeting the owner is "on your way" while the owner is still horizontal, and reporting that the blanket wants no part of this hostage situation.

## Run

```sh
python3 main.py            # writes /output/entry.txt (./output/entry.txt locally)
python3 main.py out.txt    # writes to a path you choose
python3 test_main.py       # checks the line against the gate rules
```

`main.py` holds the line (129 of the 139 characters allowed) in one constant and validates it before writing — one line, non-blank, no padding, no control characters, at most 139 characters, encodable as UTF-8 — so a bad edit fails loudly instead of producing an entry the gate would reject.

## License

MIT — see [LICENSE](LICENSE).
