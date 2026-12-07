# Christmas Day Bitcoin Call

[![make.fun](https://make.fun/badge/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e.svg)](https://make.fun/bounty/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e)
[![rank](https://make.fun/badge/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e/thommyfif/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e/rank.svg)](https://make.fun/bounty/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e/leaderboard)
[![reward](https://make.fun/badge/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e/thommyfif/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e/reward.svg)](https://make.fun/bounty/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e)

A program entry for the [make.fun bounty "Christmas Day Bitcoin Call: The Best-Reasoned BTC Forecast"](https://make.fun/bounty/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e).

## What it does

`main.py` writes a single tight English Bitcoin outlook to `/output/entry.txt` (1–800 characters): where BTC stands on 7 December 2026, the drivers that matter into the end of the year, and one Christmas Day price call with a range and a stated confidence, plus the assumptions and the events that would prove the call wrong.

## The call

## The call

Every figure in the outlook was checked against a live source on 7 December 2026 before it was written: the spot price and the weekend low (CoinGecko / Reuters), the record November and early-December spot ETF outflows (Farside Investors data via TFTC), perpetual funding near flat (CoinPerps), and the December FOMC decision and CPI dates (Federal Reserve / BLS schedules, CME FedWatch pricing).

## Sources for the figures in the outlook

- Spot price near $47,000 on 7 Dec 2026; weekend low $40,952.89, lowest since Jan 2024 — Reuters, 7 Dec 2026; CoinGecko via Bybit/MetaMask price pages.
- Spot ETF flows: record $6.2bn net outflows in November; $1.38bn out in December's first four sessions; $715.6m out on 3 Dec, $535.6m on 4 Dec — Farside Investors data via TFTC.
- ETF redemptions ~13x daily miner issuance (7-day average about −5,800 BTC/day) — Oracle of BTC daily brief, 4 Dec 2026.
- Perpetual funding near flat at about −0.0001% per 8 hours on 7 Dec, after turning negative on some venues in the 3–5 Dec flush — CoinPerps; TokenTrace, 5 Dec 2026.
- FOMC decision 9 Dec 2:00pm ET, ~95% priced for a 25bp hike to 4.00–4.25% (current range 3.75–4.00%); November CPI 10 Dec 8:30am ET — CME FedWatch via Narrowit / MPF.hk; BLS schedule.
- Crypto Fear & Greed Index at 8 (extreme fear), 6 Dec 2026 — AInvest.
- Liquidations over $7bn across 3–4 Dec, mostly longs — Alphractal data via CryptoSlate.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```
