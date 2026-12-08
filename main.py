#!/usr/bin/env python3
"""The Daily Solana Research Formula.

A small deterministic program that writes one practical AI workflow
formula for automating daily Solana market research and alerting to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).

The formula, fixed at build time on 8 Dec 2026, runs once a day at
06:55 UTC and lays out, in order, the data it reads (named sources:
Binance and CoinGecko for spot and perp prices, Coinglass for funding
and open interest, Helius RPC for on-chain activity, Birdeye for DEX
volume, LunarCrush and X for sentiment), a weighted 0-100 score with
hard action thresholds, alerting with routing and de-duplication, a
quiet-day versus volatile-day loop, and a fail-safe path for missing
feeds, retries and rate limits:

    06:55 UTC daily: 1) Pull SOL spot+perp (Binance, CoinGecko),
    funding+OI (Coinglass); Helius RPC tx count, new mints, whale
    moves; Birdeye DEX volume; LunarCrush+X sentiment. 2) Score
    0-100: trend 30, momentum 25, on-chain 25, sentiment 20; act
    only at >=70 or <=30 with 2+ signals agreeing. 3) Alert once per
    signal+level per 4h via Telegram (ops) + Discord (desk); dedup
    key SOL+signal+bucket. 4) Quiet day (<2% move, vol <70% 7d avg):
    log only; volatile (>5%): re-run hourly. 5) Fail safe: missing
    feed retries 3x, then loud STALE DATA alert; never act on stale
    data; cache 60s for rate limits.

The text is 596 characters, inside the competition gate of 1-600.
Nothing is fetched from the network and no randomness is involved,
so repeated runs write byte-identical output.
"""

import os
import sys

FORMULA = (
    "06:55 UTC daily: 1) Pull SOL spot+perp (Binance, CoinGecko), "
    "funding+OI (Coinglass); Helius RPC tx count, new mints, whale "
    "moves; Birdeye DEX volume; LunarCrush+X sentiment. "
    "2) Score 0-100: trend 30, momentum 25, on-chain 25, sentiment "
    "20; act only at >=70 or <=30 with 2+ signals agreeing. "
    "3) Alert once per signal+level per 4h via Telegram (ops) + "
    "Discord (desk); dedup key SOL+signal+bucket. "
    "4) Quiet day (<2% move, vol <70% 7d avg): log only; volatile "
    "(>5%): re-run hourly. "
    "5) Fail safe: missing feed retries 3x, then loud STALE DATA "
    "alert; never act on stale data; cache 60s for rate limits."
)


def main() -> int:
    if not 1 <= len(FORMULA) <= 600:
        print("entry text outside the 1-600 character gate", file=sys.stderr)
        return 1
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(FORMULA)
    return 0


if __name__ == "__main__":
    sys.exit(main())
