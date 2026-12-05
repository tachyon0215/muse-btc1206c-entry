# muse-btc1206c-entry

Entry for the make.fun competition [Bitcoin Closing Price on 7 December](https://make.fun/bounty/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2).

## The entry

> Bitcoin closes at $43,341 on 7 December, the midpoint of 6 December's washout range, as thin Sunday liquidity pins the post-liquidation market between exhausted sellers below and short-covering buyers above.

## Why this entry

One exact price and one sentence, with the number derived in the sentence itself: live data at production time (Coinbase daily candles, checked 2026-12-06 JST) put 6 December's washout range at a $40,810 low and a $45,871 high after the week's liquidation flush, and $43,341 is that range's midpoint — the deliberate resting point for a thin Sunday session caught between exhausted sellers and short-covering buyers. Chosen over a $40,811 defence-of-the-low call (a one-dollar-above-the-low gimmick with no room to be wrong gracefully) and a $45,443 reclaim-the-prior-close call (needs a full recovery the tape had not started). This is a text prediction only; no trade, deposit or transfer was made.

## How it works

`main.py` (Python 3, standard library only, no network, deterministic) validates and writes the fixed text to `entry.txt` in the directory named by `MAKEFUN_OUTPUT_DIR`, or `/output` when the variable is not set. The text is 207 characters, inside the 240-character gate, and holds exactly one price.

## License

MIT - see [LICENSE](LICENSE).

[![make.fun](https://make.fun/badge/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2.svg)](https://make.fun/bounty/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2?utm_source=github&utm_medium=readme&utm_campaign=u-shino-bitcoin-closing-price-on-7-december-ce99d0a2)
[![rank](https://make.fun/badge/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2/tachyon0215/muse-btc1206c-entry/rank.svg)](https://make.fun/bounty/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-shino-bitcoin-closing-price-on-7-december-ce99d0a2)
[![reward](https://make.fun/badge/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2/tachyon0215/muse-btc1206c-entry/reward.svg)](https://make.fun/bounty/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2?utm_source=github&utm_medium=readme&utm_campaign=u-shino-bitcoin-closing-price-on-7-december-ce99d0a2)
