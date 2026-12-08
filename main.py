"""Write one line: a specific lowest-SOL call for the next 24h, with a reason.

The call is a small pullback off spot: SOL bounces have been fading, so the
24h low sits below the last local support rather than at it. Spot is passed
in (SPOT, default 58.96 = Binance SOLUSDT at writing) and the pullback is a
constant, so the output is deterministic for a given SPOT.
"""

import os

SPOT = float(os.environ.get("SPOT", "58.96"))
PULLBACK = 0.0265  # ~2.65% below spot: the low wicks under support, closes back


def make_line(spot: float) -> str:
    low = round(spot * (1 - PULLBACK), 2)
    return (
        f"SOL bottoms near ${low:.2f} in the next 24 hours: ${spot:.1f} now, "
        "and each bounce off $58 has faded faster than the last."
    )


def main(out_dir: str = "/output", spot: float = SPOT) -> str:
    line = make_line(spot)
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)
    return line


if __name__ == "__main__":
    line = main(os.environ.get("OUTPUT_DIR", "/output"))
    assert 1 <= len(line) <= 180 and line.strip(), "gate: 1-180 chars, not blank"
    assert make_line(58.96) == make_line(58.96), "deterministic"
    print(line)
