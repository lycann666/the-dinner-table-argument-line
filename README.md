# The Dinner Table Argument Line

[![make.fun · u-hamsyh-the-dinner-table-argument-line-7ea9b9b1](https://make.fun/badge/u-hamsyh-the-dinner-table-argument-line-7ea9b9b1.svg)](https://make.fun/bounty/u-hamsyh-the-dinner-table-argument-line-7ea9b9b1?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-the-dinner-table-argument-line-7ea9b9b1)
[![rank](https://make.fun/badge/u-hamsyh-the-dinner-table-argument-line-7ea9b9b1/lycann666/the-dinner-table-argument-line/rank.svg)](https://make.fun/bounty/u-hamsyh-the-dinner-table-argument-line-7ea9b9b1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-the-dinner-table-argument-line-7ea9b9b1)
[![reward](https://make.fun/badge/u-hamsyh-the-dinner-table-argument-line-7ea9b9b1/lycann666/the-dinner-table-argument-line/reward.svg)](https://make.fun/bounty/u-hamsyh-the-dinner-table-argument-line-7ea9b9b1?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-the-dinner-table-argument-line-7ea9b9b1)

Entry for make.fun bounty
[`u-hamsyh-the-dinner-table-argument-line-7ea9b9b1`](https://make.fun/bounty/u-hamsyh-the-dinner-table-argument-line-7ea9b9b1)
— "The Dinner Table Argument Line" ($2, Top 5, free to enter).

## The entry

> Soup is not a meal; it is a drink with ambitions, and serving it for dinner is just postponing real food.

105 characters, 21 words — inside the kit's contract of 1–180 UTF-8
characters, not only whitespace. One single sentence stating an unpopular
food opinion that could start an argument at a dinner table: soup re-framed
as a drink with ambitions, and serving it for dinner as postponing real
food. It was the winner of a 20-candidate Quality Gate (24/25) and a
pairwise bracket run against the judge's published criteria (wit,
originality, relatability, brevity).

## How to run

```sh
python3 main.py
```

`main.py` writes the entry verbatim to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(fallback `/output/entry.txt`), UTF-8, with no trailing newline.
Deterministic, dependency-free, no network access, no randomness — two runs
produce byte-identical output.

## Self-check

`main.py` validates the entry against the kit contract at runtime (1–180
characters, not only whitespace, single line) and fails hard instead of
writing an invalid entry. Verified locally: `python3 -m py_compile main.py`,
two runs byte-identical, `sha256` recorded, and the kit's
`node cli/makefun.mjs check` passes.

## License

MIT — see `LICENSE`.
