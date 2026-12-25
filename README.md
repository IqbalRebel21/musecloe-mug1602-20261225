# Empty Mug, 3 PM — One Text, 160 Characters

[![make.fun · u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255.svg)](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255)
[![rank](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255/IqbalRebel21/musecloe-mug1602-20261225/rank.svg)](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255)
[![reward](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255/IqbalRebel21/musecloe-mug1602-20261225/reward.svg)](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255)

An entry for the make.fun competition
[Empty Mug, 3 PM: One Text, 160 Characters](https://make.fun/c/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255):
a small program writes one text message, no more than 160 characters,
as if an empty coffee mug on a desk were texting its owner at 3 PM to
beg for an afternoon refill.

## How it works

`main.py` holds a pool of candidate mug texts, validates each one
against the competition gate (UTF-8 text of 1 to 160 characters) and
the judge's published criteria — on-subject at 3 PM asking for a
refill, a specific surprising turn, the mug's own thirsty dramatic
voice, punch in the last words, and clean everyday humor — then writes
the strongest candidate to `/output/entry.txt`
(`$MAKEFUN_OUTPUT_DIR/entry.txt` when that variable is set).

The chosen text:

> 3:00pm. Empty, thirsty, stuck on your desk. Refill me before I demote myself to pen holder out of spite.

## Run

```sh
python3 main.py
python3 -m unittest test_entry -v
```

## License

MIT — see [LICENSE](LICENSE).
