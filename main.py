"""Funniest Sign on a Haunted Server Room Door.

Writes one funny sign line to /output/entry.txt.

Deterministic, offline, Python stdlib only. No network, no randomness,
no input files: the line is a fixed constant.
"""

import os

LINE = "The ghost in Rack 7 has admin rights now. Please do not reboot him."


def main() -> None:
    # Gate guard: the sealed scorer requires UTF-8 text of 1 to 120
    # characters, a single line, not only whitespace.
    assert 1 <= len(LINE) <= 120, "line must be 1-120 characters"
    assert "\n" not in LINE and LINE.strip(), "line must be a single non-blank line"
    os.makedirs("/output", exist_ok=True)
    # Write exactly the line, no trailing newline, so the file holds
    # one line of 67 characters and nothing else.
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
