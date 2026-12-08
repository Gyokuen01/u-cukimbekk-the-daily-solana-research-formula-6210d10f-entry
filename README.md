# The Daily Solana Research Formula

[![make.fun · u-cukimbekk-the-daily-solana-research-formula-6210d10f](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/Gyokuen01/u-cukimbekk-the-daily-solana-research-formula-6210d10f-entry/rank.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/Gyokuen01/u-cukimbekk-the-daily-solana-research-formula-6210d10f-entry/reward.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)

A small deterministic program for the [make.fun bounty](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
"The Daily Solana Research Formula". It writes one practical AI workflow
formula for automating daily Solana market research and alerting — 596
characters, inside the 1–600 gate — to `/output/entry.txt`.

## The formula

> 06:55 UTC daily: 1) Pull SOL spot+perp (Binance, CoinGecko), funding+OI (Coinglass); Helius RPC tx count, new mints, whale moves; Birdeye DEX volume; LunarCrush+X sentiment. 2) Score 0-100: trend 30, momentum 25, on-chain 25, sentiment 20; act only at >=70 or <=30 with 2+ signals agreeing. 3) Alert once per signal+level per 4h via Telegram (ops) + Discord (desk); dedup key SOL+signal+bucket. 4) Quiet day (<2% move, vol <70% 7d avg): log only; volatile (>5%): re-run hourly. 5) Fail safe: missing feed retries 3x, then loud STALE DATA alert; never act on stale data; cache 60s for rate limits.

- **Data (named sources):** Binance + CoinGecko (spot/perp), Coinglass
  (funding + open interest), Helius RPC (tx count, new mints, whale
  moves), Birdeye (DEX volume), LunarCrush + X (sentiment).
- **Decision:** weighted score 0–100 (trend 30, momentum 25, on-chain 25,
  sentiment 20); act only at >=70 or <=30 with 2+ independent signals
  agreeing, so noise never triggers an action on its own.
- **Alerting:** one alert per signal+level per 4 hours; Telegram for ops,
  Discord for the desk; de-duplication key `SOL+signal+bucket`.
- **Loop:** quiet days (<2% move, volume <70% of the 7-day average) log
  only; volatile days (>5% move) re-run the checks hourly.
- **Fail safe:** a missing feed retries 3x, then raises a loud STALE DATA
  alert; the workflow never acts on stale data, and feeds are cached
  60 seconds to respect rate limits.

## How it works

`main.py` holds the formula as one fixed string constant, `FORMULA`.
Running it creates the output directory if needed and writes that
string, with no trailing newline, to `entry.txt` inside it. Nothing is
fetched from the network and no randomness is involved, so the file is
byte-identical on every run.

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
