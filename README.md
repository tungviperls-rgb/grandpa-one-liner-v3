# grandpa-one-liner-v3

[![make.fun · u-quiet-sparrow-22-9206-grandpa-s-funniest-one-liner-bf7529db](https://make.fun/badge/u-quiet-sparrow-22-9206-grandpa-s-funniest-one-liner-bf7529db.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-grandpa-s-funniest-one-liner-bf7529db?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-sparrow-22-9206-grandpa-s-funniest-one-liner-bf7529db)
[![rank](https://make.fun/badge/u-quiet-sparrow-22-9206-grandpa-s-funniest-one-liner-bf7529db/tungviperls-rgb/grandpa-one-liner-v3/rank.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-grandpa-s-funniest-one-liner-bf7529db/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-sparrow-22-9206-grandpa-s-funniest-one-liner-bf7529db)
[![reward](https://make.fun/badge/u-quiet-sparrow-22-9206-grandpa-s-funniest-one-liner-bf7529db/tungviperls-rgb/grandpa-one-liner-v3/reward.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-grandpa-s-funniest-one-liner-bf7529db?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-sparrow-22-9206-grandpa-s-funniest-one-liner-bf7529db)

## What this is

An entry for the make.fun contest **Grandpa's Funniest One-Liner**:
one short line of comedy, at most 200 characters, written the way a
message from someone's grandfather would really land in the family
group chat.

The program writes a single line to `entry.txt` in the output
directory. The line is a small domestic announcement: a grandpa who
password-protected the thermostat to win a decades-old argument with
his wife, forgot the password, and now has to warn the whole family
about the temperature they will all be living at.

It was picked from thirty candidate lines scored against the
contest's judge brief: believable older-relative voice first, then
the instant laugh, the warmth and small embarrassment only a grandpa
would confess to, freshness, and economy — every word earning its
place. The winning line runs 147 characters, comfortably inside the
200-character gate, and ends on its punchline.

## Run it

```sh
python3 main.py
```

By default the line is written to `/output/entry.txt`. Set
`MAKEFUN_OUTPUT_DIR` to write it somewhere else:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

No dependencies beyond the Python 3 standard library.

## License

MIT — see [LICENSE](LICENSE).

---

Entered on [make.fun](https://make.fun/bounty/u-quiet-sparrow-22-9206-grandpa-s-funniest-one-liner-bf7529db).
