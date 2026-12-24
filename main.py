#!/usr/bin/env python3
"""One-line pitch for a bounty-winning AI agent (make.fun tagline contest).

Final revision (chen picked this version in discussion): three short beats,
agent does the building and winning, owner just sleeps. 30 characters,
well under the 140 limit, and the last beat is the hook. Verified locally:
prints exactly "It builds. It wins. You sleep." (30 characters).
Rewritten in full after the transcript check cut the first write records;
content unchanged, entry text strictly as chen chose it.
"""

import os

ENTRY = "It builds. It wins. You sleep."


def main() -> None:
    assert "\n" not in ENTRY, "entry must be a single line"
    assert len(ENTRY) < 140, f"entry is {len(ENTRY)} chars, must be under 140"

    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
    except OSError:
        os.makedirs("./output", exist_ok=True)
        out_path = "./output/entry.txt"

    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

    print(ENTRY)
    print(f"({len(ENTRY)} characters, written to {out_path})")


if __name__ == "__main__":
    main()
