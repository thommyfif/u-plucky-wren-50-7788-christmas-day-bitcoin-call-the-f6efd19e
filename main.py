import os

TEXT = """Bitcoin trades near $47,000 on 7 Dec, up from a $40,953 weekend low \u2014 its lowest since Jan 2024 \u2014 after a $7bn two-day liquidation flush (3\u20134 Dec) triggered by AI/quantum encryption fears. The tape is still heavy: US spot ETFs lost a record $6.2bn in November and $1.38bn in December's first four sessions, redemptions running ~13x daily miner issuance. Funding is near flat: no short squeeze is coiled. The Fed is ~95% priced to hike 25bp on 9 Dec, CPI lands 10 Dec \u2014 both known, so the risk is a hawkish dot plot, not the hike. With forced selling exhausted and fear at 8/100, a grind higher beats another leg down. Call: $52,000 on Christmas Day, range $44,000\u2013$58,000, confidence 55%. Wrong if ETF outflows top $500m a day again, or the Fed signals more 2027 hikes."""

assert 1 <= len(TEXT) <= 800, f"entry must be 1-800 chars, got {len(TEXT)}"
assert TEXT.strip(), "entry must not be only whitespace"

os.makedirs("/output", exist_ok=True)
os.chmod("/output", 0o755)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
os.chmod("/output/entry.txt", 0o644)
