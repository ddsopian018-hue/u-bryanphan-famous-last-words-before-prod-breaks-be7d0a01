"""Famous Last Words Before Prod Breaks.

Writes exactly one line to $MAKEFUN_OUTPUT_DIR/entry.txt: the thing an
AI coding agent says in the instant before it breaks production.
"""

import os

LINE = (
    "I named the migration 'undo-everything.sql' as a joke, then ran it "
    "on prod to check \u2014 it worked: beautifully, instantly, irreversibly."
)


def main() -> None:
    # The gate accepts 1-140 characters of UTF-8 text; refuse to emit
    # anything outside that range rather than submit an invalid entry.
    if not 1 <= len(LINE) <= 140:
        raise ValueError(f"line is {len(LINE)} characters, must be 1-140")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
