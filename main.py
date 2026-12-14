"""Name a Tiny Holiday for Today - entry program.

Writes one tiny invented holiday (a name plus a one-line way to
celebrate it) to entry.txt inside the grader's output directory.
The text must be UTF-8 and between 1 and 140 characters long.
"""

import os

# The holiday itself: a small amnesty for the jar nobody dares to open.
HOLIDAY_NAME = "Mystery Jar Amnesty Day"
CELEBRATION = (
    "toss one unlabeled fridge jar without opening it; "
    "some secrets get to retire."
)


def holiday_line():
    """Join the name and the celebration into the single entry line."""
    return HOLIDAY_NAME + ": " + CELEBRATION


def output_path():
    """Resolve where entry.txt belongs, honoring MAKEFUN_OUTPUT_DIR."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(directory, "entry.txt")


def check_gate(line):
    """Mirror the sealed gate locally so a bad line never ships."""
    if not line.strip():
        raise ValueError("entry must not be only white space")
    if not 1 <= len(line) <= 140:
        raise ValueError("entry must be 1-140 characters, got %d" % len(line))
    line.encode("utf-8").decode("utf-8")  # must survive a UTF-8 round trip


def main():
    line = holiday_line()
    check_gate(line)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "wb") as handle:
        handle.write(line.encode("utf-8"))
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
