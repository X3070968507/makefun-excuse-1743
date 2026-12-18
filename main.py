"""ExcuseForge: write one funny excuse for being late to work.

The bounty asks for a single line of at most 160 characters.
The grader runs this file and reads /output/entry.txt.
"""

import os

LINE = (
    "Sorry I'm late: my alarm clock joined a union, my goldfish "
    "hid my left shoe, and traffic held a parade in my honor."
)

MAX_CHARS = 160


def output_path() -> str:
    """Return where the entry text belongs in this environment."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(directory, "entry.txt")


def main() -> None:
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
