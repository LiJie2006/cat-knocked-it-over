"""One-line entry for the make.fun bounty: The Funniest One-Line Excuse Your Cat Gave for Knocking It Over."""

import os
from pathlib import Path

ENTRY = (
    "I didn't knock it off the table, I was testing gravity for "
    "the household, and you're welcome — it still works."
)


def main() -> None:
    # Print the entry and, when asked, save it for the grader.
    print(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        Path(output_dir).mkdir(parents=True, exist_ok=True)
        (Path(output_dir) / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
