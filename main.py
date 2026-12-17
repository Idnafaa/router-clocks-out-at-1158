"""The router's confession, deadpan and in one sentence.

The reframe is the joke: it is not dying nightly, it is clocking out at
the exact moment its owner says the words that end every evening.
"""

import os
from pathlib import Path

MAX_LENGTH = 280

CONFESSION_START = "I don't die at 11:58 every night; I clock out the second "
CONFESSION_END = (
    "you say 'one more episode,' because someone in this house "
    "has to have boundaries."
)


def main() -> None:
    line = CONFESSION_START + CONFESSION_END
    if not 1 <= len(line) <= MAX_LENGTH or "\n" in line:
        raise ValueError(f"line of {len(line)} chars outside the gate")
    folder = Path(
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
