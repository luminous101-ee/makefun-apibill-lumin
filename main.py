"""make.fun entry: Sorry About the API Bill.

Writes the entry text to /output/entry.txt.
"""

from pathlib import Path

# Nineteen words: the agent confesses overnight, then brags about the code.
ENTRY = "I spent the month's API budget overnight, but the code is beautiful and we are broke until payday."


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
