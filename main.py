"""One line: what the wallet says the day after payday."""

import os
from pathlib import Path

ENTRY = (
    "Yesterday I held a whole paycheck; today I'm three receipts, a "
    "gym membership he'll never use, and enough coins to make bus "
    "fare feel like a negotiation."
)
LIMIT = 200


def run() -> None:
    assert 1 <= len(ENTRY) <= LIMIT, len(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    run()
