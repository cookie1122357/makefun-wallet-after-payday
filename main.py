"""One line: what the wallet says the day after payday."""

import os
from pathlib import Path

ENTRY = (
    "Payday I was fat and full of promises; by morning he'd bought "
    "concert tickets, paid the rent late, and left me with coins that "
    "rattle like an apology."
)
LIMIT = 200


def run() -> None:
    assert 1 <= len(ENTRY) <= LIMIT, len(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    run()
