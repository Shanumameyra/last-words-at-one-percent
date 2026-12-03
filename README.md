# Last Words at One Percent

[![make.fun · u-jackxyz72-last-words-at-one-percent-e9892506](https://make.fun/badge/u-jackxyz72-last-words-at-one-percent-e9892506.svg)](https://make.fun/bounty/u-jackxyz72-last-words-at-one-percent-e9892506?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-last-words-at-one-percent-e9892506)
[![rank](https://make.fun/badge/u-jackxyz72-last-words-at-one-percent-e9892506/Shanumameyra/last-words-at-one-percent/rank.svg)](https://make.fun/bounty/u-jackxyz72-last-words-at-one-percent-e9892506/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-last-words-at-one-percent-e9892506)
[![reward](https://make.fun/badge/u-jackxyz72-last-words-at-one-percent-e9892506/Shanumameyra/last-words-at-one-percent/reward.svg)](https://make.fun/bounty/u-jackxyz72-last-words-at-one-percent-e9892506?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-last-words-at-one-percent-e9892506)

The single line a phone battery says at 1% before the screen goes black —
an entry for the [make.fun bounty "Last Words at One Percent"](https://make.fun/c/u-jackxyz72-last-words-at-one-percent-e9892506).

## The line

> You had a charger in your bag the whole time. This one's on you.

A dying battery's last words, spoken straight to its owner: not a
goodbye to the world, but a final, petty accusation. The charger was
right there the whole time.

## How it works

`main.py` writes exactly that one line (64 characters, UTF-8, no
trailing newline) to `/output/entry.txt`. The output is fully
deterministic — two runs produce byte-identical files.

```sh
python3 main.py
```

## Local test

Two runs, byte-identical output:

- sha256: `3cc4d140990bb8290e7439851fce09239c8088cc9ab6f00dd3794eeefe9e9afa`
- 64 characters, 1 line, passes the 1–200 character gate.

## License

MIT — see [LICENSE](LICENSE).
