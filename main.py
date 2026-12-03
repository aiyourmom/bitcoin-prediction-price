import os

# Bitcoin Prediction Price Tomorrow: forecast for the December 6 close.
# Anchors (checked 3 Dec 2026 ~22:00 WIB): BTC ~$52,900 after an 11% crash
# to a two-year low near $52,000 on the NSA quantum warning; Dec 2 close $58,935.
# Gate: entry.txt must be UTF-8, 1-280 characters, not whitespace-only.
TEXT = "Bitcoin closes December 6 at $54,800. The Dec 3 crash, 11% to a two-year low at $52,000, was panic over the NSA quantum warning, not a protocol failure, so dip buyers lift it off the low, but outflows and Fed nerves cap the bounce below $55,000. Wrong if it closes below $52,000."

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
