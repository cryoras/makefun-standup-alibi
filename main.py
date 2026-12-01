"""Write the deterministic Standup Alibi Sprint entry."""

import os
from pathlib import Path


ENTRY = "I missed morning standup because the plumber handed me a wrench and said he'd be right back, which was apparently his two weeks' notice."


def main():
    if not 1 <= len(ENTRY) <= 180 or not ENTRY.strip():
        raise ValueError("Entry must contain 1-180 characters and not be blank")
    if ENTRY.splitlines() != [ENTRY] or ENTRY.endswith(("\n", "\r")):
        raise ValueError("Entry must be exactly one line with no trailing newline")

    output_path = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
