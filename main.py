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
    "Sorry I'm late \u2014 the lift broke down and I had to climb "
    "nine floors behind a man carrying a trombone."
)


def main() -> None:
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    directory = os.path.dirname(out)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
