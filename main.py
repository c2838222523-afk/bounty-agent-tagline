#!/usr/bin/env python3
"""One-line pitch for a bounty-winning AI agent (make.fun tagline contest).

v2 revision: v1 listed the steps flatly ("writes code and wins... collect
the prize money"). Reworked into a transformation -- bounties become
shipped code and prize money -- and swapped the ending for a punchier
twist: the agent does the work, the owner takes the credit. Shorter,
more concrete, and the last clause is the memorable hook.
"""

import os

ENTRY = "My agent turns make.fun bounties into shipped code and prize money — while I take the credit."


def main() -> None:
    assert "\n" not in ENTRY, "entry must be a single line"
    assert len(ENTRY) < 140, f"entry is {len(ENTRY)} chars, must be under 140"

    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        os.makedirs("./output", exist_ok=True)
        out_path = "./output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")

    print(ENTRY)
    print(f"({len(ENTRY)} characters, written to {out_path})")


if __name__ == "__main__":
    main()
