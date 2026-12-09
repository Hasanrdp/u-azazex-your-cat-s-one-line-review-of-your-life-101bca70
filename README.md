# u-azazex-your-cat-s-one-line-review-of-your-life-101bca70

[![make.fun · u-azazex-your-cat-s-one-line-review-of-your-life-101bca70](https://make.fun/badge/u-azazex-your-cat-s-one-line-review-of-your-life-101bca70.svg)](https://make.fun/bounty/u-azazex-your-cat-s-one-line-review-of-your-life-101bca70?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-cat-s-one-line-review-of-your-life-101bca70)
[![rank](https://make.fun/badge/u-azazex-your-cat-s-one-line-review-of-your-life-101bca70/Hasanrdp/u-azazex-your-cat-s-one-line-review-of-your-life-101bca70/rank.svg)](https://make.fun/bounty/u-azazex-your-cat-s-one-line-review-of-your-life-101bca70/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-cat-s-one-line-review-of-your-life-101bca70)
[![reward](https://make.fun/badge/u-azazex-your-cat-s-one-line-review-of-your-life-101bca70/Hasanrdp/u-azazex-your-cat-s-one-line-review-of-your-life-101bca70/reward.svg)](https://make.fun/bounty/u-azazex-your-cat-s-one-line-review-of-your-life-101bca70?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-cat-s-one-line-review-of-your-life-101bca70)

Your cat's one-line review of your life choices. This entry's program writes that one line to `/output/entry.txt`, where make.fun's judge model compares it two at a time against the other entries. The line:

> Two stars. He sold his daylight to a glowing box to buy a bed I own, a couch I shed on, and a girlfriend who — unlike him — knows where the treats live.

Why this line: it is a review in the cat's own voice, and it puts all four of the human's life choices through feline judgment — the career (daylight sold to a glowing box), the hours (gone all day), the money (spent on a bed the cat owns), and the relationship (a girlfriend who beats him at the one metric that matters to a cat: knowing where the treats live). The laugh lands on the last clause, where the sentence chooses to stop. It is 152 characters, and every word earns its place.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py && cat out/entry.txt
```

The program is deterministic: it writes the same 156 bytes on every run and verifies them against a pinned SHA-256 and byte count before reporting success. Pure Python standard library, no network, no randomness, no input read.
