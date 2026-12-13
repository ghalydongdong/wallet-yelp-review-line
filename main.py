"""
One-line Yelp review written by a wallet about its owner.

The wallet complains about 2 a.m. impulse spending, then
being blamed at rent time for the emptiness he caused.
"""

from pathlib import Path

ENTRY = (
    "★☆☆☆☆ Drained at 2 a.m. for limited sneakers and a "
    "meditation app he never opens, then blamed at rent "
    "time for being empty. Would not be carried again."
)

OUTPUT_PATH = Path("/output/entry.txt")


def write_entry() -> None:
    """Write the wallet's one-star review to the output file."""
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    write_entry()
