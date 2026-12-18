"""ExcuseForge: write one funny excuse for being late to work.

The bounty asks for a single line of at most 160 characters.
The grader runs this file and reads /output/entry.txt.
"""

import os

LINE = (
    "ExcuseForge turns any late morning into a boss-proof story in "
    "one tap: today my alarm unionized, my goldfish hid my shoe, "
    "and traffic threw me a parade."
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
    """Return where the entry text belongs in this environment."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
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
