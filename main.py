"""One Line Only: The Late-for-Work Excuse Contest.

Writes exactly one line of UTF-8 text -- the funniest excuse for being
late to work -- to /output/entry.txt.

Pure standard library, deterministic: the same bytes on every run.
The output path can be overridden with the ENTRY_OUTPUT environment
variable for local testing; the default is /output/entry.txt, which
is the path the grader reads.
"""

import os

LINE = (
    "Sorry I'm late \u2014 I got stuck behind a funeral procession "
    "for a goldfish and it felt rude to overtake."
)


def validate_line(line: str) -> None:
    """Fail loudly if the entry line would fail the contest gate.

    The gate requires /output/entry.txt to be UTF-8 text of 1 to 120
    characters, not only white space, on a single line. Checking here
    means a bad line can never be written silently.
    """
    if not line or not line.strip():
        raise ValueError("entry line is blank or only white space")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")
    if not 1 <= len(line) <= 120:
        raise ValueError(
            f"entry line must be 1-120 characters, got {len(line)}"
        )
    line.encode("utf-8")  # raises UnicodeEncodeError if not encodable


def main() -> None:
    validate_line(LINE)
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    directory = os.path.dirname(out)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
