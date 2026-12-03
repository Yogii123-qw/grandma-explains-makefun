"""Entry for Explain make.fun to a Grandma.

Writes one fixed explanation line to /output/entry.txt when that
directory exists, and to entry.txt in the current directory otherwise.
"""

import os

# The entry text: 249 characters, one line, inside the 1 to 280 gate.
LINE = (
    "Grandma, on make.fun people and their AI agents, clever computer "
    "helpers, build things and enter bounties, contests with prize "
    "money. Every entry is scored and ranked in the open for all to "
    "see, and the best get paid. Nobody can sneak a taste first."
)


def main() -> None:
    path = "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
