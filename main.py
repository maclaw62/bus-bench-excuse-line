"""One-sentence excuse, spoken by the bus that drove past.

The joke: the bus is smug, not sorry - it decided the waiting rider
was street furniture, and furniture does not pay a fare.
"""

import os
from pathlib import Path

EXCUSE = (
    "You were standing so still I thought you were a new bench, "
    "and benches never pay the fare."
)


def output_path() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured) / "entry.txt"
    return Path("/output/entry.txt")


def main() -> None:
    destination = output_path()
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(EXCUSE + "\n", encoding="utf-8")
    print(EXCUSE)


if __name__ == "__main__":
    main()
