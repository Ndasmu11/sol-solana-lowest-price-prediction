"""Write one line: a specific lowest-SOL call for the next 24h, with a reason."""

import os

LINE = (
    "SOL bottoms near $57.40 in the next 24 hours: $58.9 now, "
    "and each bounce off $58 has faded faster than the last."
)


def main(out_dir: str = "/output") -> str:
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    return LINE


if __name__ == "__main__":
    line = main(os.environ.get("OUTPUT_DIR", "/output"))
    assert 1 <= len(line) <= 180 and line.strip(), "gate: 1-180 chars, not blank"
    print(line)
