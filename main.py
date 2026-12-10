"""Emit the one-line joke about a phone dying at 1% battery.

The grader runs this program and reads entry.txt from the output
directory it provides, so the line is written there and nowhere else.
"""

import os

# Vowels are the first casualty: at 1% there is no charge left for
# complete sentences, only for begging a charger to arrive in time.
LINE = (
    "At 1% I text 'chrgr pls' — complete sentences are for people "
    "whose phone will live to see the reply."
)


def output_directory():
    """Resolve where the grader expects entry.txt to land."""
    for variable in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(variable)
        if value:
            return value
    return "/output"


def write_entry():
    folder = output_directory()
    os.makedirs(folder, exist_ok=True)
    destination = os.path.join(folder, "entry.txt")
    with open(destination, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    write_entry()
