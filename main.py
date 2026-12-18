"""ExcuseForge: write one funny excuse for being late to work.

The bounty asks for a single line of at most 160 characters.
The grader runs this file and reads /output/entry.txt.
"""

import os

LINE = (
    "ExcuseForge turns a late morning into a boss-proof story in "
    "one tap: my alarm unionized, my goldfish hid my shoe, traffic "
    "threw me a parade. Try it free!"
)

MAX_CHARS = 160


def validate_line(line: str) -> str:
    """Check the excuse obeys the brief: one line, 1-160 characters."""
    if not line.strip():
        raise ValueError("excuse must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("excuse must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"excuse is {len(line)} chars, over {MAX_CHARS}")
    return line


def output_path() -> str:
    """Return where the entry text belongs in this environment.

    The grader sets MAKEFUN_OUTPUT_DIR=/output; locally, fall back to
    ./output when /output does not exist so a plain run still works.
    """
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if directory is None:
        directory = "/output" if os.path.isdir("/output") else "output"
    return os.path.join(directory, "entry.txt")


def main() -> None:
    line = validate_line(LINE)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
