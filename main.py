"""Emit the dog's verdict on its human, one line only."""

import os
from pathlib import Path

CEILING = 199

# Two stars on paper, five in practice: that gap is the whole review.
VERDICT = (
    "Two stars: he talks to a glowing rectangle all day and shushes me "
    "for breathing near his socks, yet he cannot sleep until he has "
    "checked I am still on the rug. Staying."
)


# The rug check at bedtime outweighs every shush that came before it.
def deliver() -> None:
    if not 1 <= len(VERDICT) <= CEILING:
        raise ValueError(f"verdict runs {len(VERDICT)} chars, ceiling is {CEILING}")
    destination = Path(os.environ.get("OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(VERDICT + "\n", encoding="utf-8")


if __name__ == "__main__":
    deliver()
