"""Last Words at 1 Percent.

Writes the phone's last words as its battery hits 1% to
/output/entry.txt: a single line, under 200 characters.

Standard library only.
"""

import os

ENTRY = (
    "At 1%. I saw your message hours ago. I just didn't "
    "want to reply. Goodbye."
)


def main() -> None:
    line = " ".join(ENTRY.split()).strip()
    assert 1 <= len(line) <= 199, f"entry length {len(line)} out of range"
    assert "\n" not in line and "\r" not in line
    assert line == line.strip(), "entry has leading/trailing whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
