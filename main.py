"""The Comment Above the Code.

Writes one line to /output/entry.txt: the comment a developer left
above fragile production code.
"""

import os

ENTRY = "// Don't touch this. The tests pass because they test the bug, not the code."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
