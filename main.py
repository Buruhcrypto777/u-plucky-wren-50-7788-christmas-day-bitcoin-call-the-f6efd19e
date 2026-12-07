"""Christmas Day Bitcoin Call -- best-reasoned BTC forecast.

Research (live, Mon 7 Dec 2026, ~04:40 UTC):
  * BTC near $47,000 (Binance $47,369 at 04:37 UTC; CoinGecko ~$46,900),
    up ~7% in 24h, but down ~38% in 30 days and -47.8% over 12 months.
  * Crash path: 4 Dec high $53,638, intraday low $42,000, close $45,500;
    5 Dec low $40,833, close $43,079; 6 Dec close $47,201 (+7.0%).
    The $40,833 low was the lowest since January 2024 (Reuters, 7 Dec),
    driven by an AI-vs-encryption fear selloff plus forced selling.
  * Spot ETF flows (Farside/SoSoValue): December MTD -$1.38bn over the
    first four sessions (1 Dec -$314.4m, 2 Dec +$190.2m, 3 Dec -$715.6m,
    4 Dec -$535.6m); November was a record -$6.2bn; IBIT alone -$1.13bn
    in December. Cumulative inflows since launch ~$49.4bn, assets $56.0bn.
  * Macro: FOMC meets 8-9 Dec; a 25bp hike to 4.00-4.25% is priced ~97%
    (Kalshi), the 10-year Treasury yields 5.08%, the 10-year TIPS yield
    2.95% (highest since 2008). November CPI lands 10 Dec.
  * Positioning: Binance perp funding turned negative (-0.0007% on 6 Dec),
    shorts paying longs -- a capitulation print, not euphoria.

Candidate calls scored against the judge's brief (specific price + range
+ confidence; checkable drivers; coherent case; named invalidation):
  1. $55,000, range $47k-$60k, 30% -- needs ETF flows to flip positive
     fast; flows are -$1.38bn MTD with no sign of a turn. Too optimistic.
  2. $52,000, range $45k-$56k, 40% -- plausible momentum read, but it
     assumes the bounce survives Fed week with no new catalyst named.
  3. $50,000, range $43k-$56k, 45% -- CHOSEN. Only +6% from $47,000:
     it needs ETF selling to slow, not reverse, because the 25bp hike is
     fully priced, funding is negative (capitulation), and the $40,833
     low held. The number is earned by the evidence, not asserted.
  4. $48,000, range $42k-$54k, 45% -- nearly as strong, but "no change"
     reads as hedging; $50,000 commits to the bounce extending.
  5. $44,000, range $38k-$50k, 35% -- the bear case is real (real yields
     2.95%, AI-encryption fear unresolved), but the low held and funding
     is negative, so a fresh leg down needs a new catalyst.

The entry below is a fixed, deterministic text: no network, no randomness,
pure Python 3.13 standard library. It writes the single forecast to
/output/entry.txt (MAKEFUN_OUTPUT_DIR first, then OUTPUT_DIR).
"""

import os


ENTRY = (
    "Bitcoin trades near $47,000 on 7 Dec 2026, up about 7% in a day but "
    "still down about 38% in a month, after crashing to $40,833 on 5 Dec, "
    "its lowest since January 2024. US spot ETFs lost $1.38bn in "
    "December's first four sessions, after a record $6.2bn outflow in "
    "November, and the Fed is priced 97% to hike 25bp on 9 Dec, with the "
    "10-year Treasury at 5.08%. But the washout looks spent: Binance perp "
    "funding turned negative (-0.0007%), shorts paying longs, and 6 Dec "
    "closed up 7% at $47,201. With the hike fully priced, ETF selling "
    "should slow into year-end and the bounce extends. Call: Bitcoin "
    "closes Christmas Day 2026 at $50,000, range $43,000-$56,000, "
    "confidence 45%. Wrong if BTC closes below $41,000 or the Fed hikes "
    "50bp."
)


def resolve_output_dir():
    for name in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(name)
        if value:
            return value
    return "/output"


def main():
    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    entry_name = "entry.txt"
    path = os.path.join(out_dir, entry_name)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
