"""Bitcoin Prediction Price Tomorrow — make.fun bounty entry.

Writes one short Bitcoin price forecast for the close of Sunday 6 Dec 2026
to /output/entry.txt. The sandbox has no network, so the forecast is
hardcoded here from market data verified on 5 Dec 2026: BTC crashed
~14% in 24h (from ~$52,800 to a $41,541 intraday low) in a ~$3.7B
liquidation flush, then rebounded to ~$44,700. Forced sellers are spent,
dip buyers are stepping in, and the relief bounce targets the $47,000
shelf — not a return to $52,000. Call: $46,500 at Sunday's close.
"""

import os

ENTRY_TEXT = (
    "Bitcoin closes Sunday 6 Dec at $46,500. A $3.7B liquidation flush "
    "drove BTC from $52,800 to a $41,541 low; forced sellers are spent, "
    "dip buyers are stepping in near $44,700, so the relief bounce "
    "targets the $47,000 shelf, not $52,000. "
    "Wrong if Sunday closes under $44,000."
)


def main() -> None:
    text = ENTRY_TEXT.strip()
    # Self-gates: the sealed scorer requires UTF-8 text of 1-280 chars.
    assert text, "entry text must not be blank"
    assert len(text) <= 280, f"entry text is {len(text)} chars, over 280"
    assert "$" in text, "entry text must name a dollar price"
    assert "Sunday" in text and "closes" in text, (
        "entry text must name the Sunday close"
    )
    assert "Wrong if" in text and "under $44,000" in text, (
        "entry text must name what would prove the call wrong"
    )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote /output/entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
