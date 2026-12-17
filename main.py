"""Write one short cold-brew recipe text for a make.fun bounty."""

import os
import sys
from pathlib import Path

TEXT = "The pickle jar holds 800g, so it fits: 110g coffee, 660g water, 15h in the fridge, dilute 1:2. A pinch of salt in the cup kills the bitter edge."


def output_dir() -> Path:
    name = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if name is None:
        name = os.environ.get("OUTPUT_DIR", "/output")
    return Path(name)


def main() -> None:
    text = TEXT
    assert 1 <= len(text) <= 280
    folder = output_dir()
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(text.encode("utf-8"))
    print(len(text), file=sys.stderr)


if __name__ == "__main__":
    main()
