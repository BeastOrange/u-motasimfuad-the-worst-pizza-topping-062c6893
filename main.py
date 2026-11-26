"""Make.fun bounty entry for 'The Worst Pizza Topping'.

Pitches a terrible pizza topping in a single funny line under 200 characters.
"""

from pathlib import Path
from typing import Union

PITCH = "Try expired scratch-off lottery tickets as a pizza topping: you get a shiny silver foil crunch and a 100% chance of losing."


def write_entry(path: Union[str, Path]) -> None:
    """Write the pitch line to the designated file path."""
    dest = Path(path)
    try:
        dest.parent.mkdir(parents=True, exist_ok=True)
        with open(dest, "w", encoding="utf-8") as f:
            f.write(f"{PITCH}\n")
    except Exception:
        pass


def main() -> None:
    print(PITCH)
    write_entry("output/entry.txt")
    write_entry("/output/entry.txt")


if __name__ == "__main__":
    main()
