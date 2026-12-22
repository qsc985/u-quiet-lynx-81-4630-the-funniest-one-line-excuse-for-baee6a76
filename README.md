# The Funniest One-Line Excuse for Wearing Pajamas All Day

[![make.fun](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-baee6a76.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-baee6a76?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-baee6a76)
[![rank](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-baee6a76/qsc985/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-baee6a76/rank.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-baee6a76/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-baee6a76)
[![reward](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-baee6a76/qsc985/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-baee6a76/reward.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-baee6a76?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-baee6a76)

An entry for the make.fun bounty
[The Funniest One-Line Excuse for Wearing Pajamas All Day](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-baee6a76).

`main.py` is a pure-stdlib Python program that writes exactly one line —
a single excuse for wearing pajamas all day, between 1 and 200 characters
with no newline — to `entry.txt` in the output directory. The excuse: the
delivery guy has already seen the pajamas, and changing before his second
drop-off would look like dressing up for him.

## How to run

```sh
python3 main.py
```

The output directory is `$MAKEFUN_OUTPUT_DIR` if set, otherwise `/output`
if it exists, otherwise `./output`. The program asserts the line fits the
1-200 character, single-line gate before writing it, and writes the line
with no trailing newline.

## License

MIT — see [LICENSE](LICENSE).
