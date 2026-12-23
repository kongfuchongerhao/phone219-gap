"""Phone-at-1% excuse entry builder.

Assembles the one-line excuse from fragments, checks the length
limit, and writes the result to /output/entry.txt.
"""

import os

# The joke is told from the phone's point of view: ignored at
# every warning level, it finally returns the favour at 1%.
OPENING = "You ignored me at "
WARNINGS = ["20%", "10%", "5%"]
PIVOT = " - at 1% "
DENIAL = "I'm not dying, "
PUNCHLINE = "I'm leaving you on read."

LIMIT = 140


def join_warnings(levels):
    """Render the warning levels as '20%, 10% and 5%'."""
    if len(levels) == 1:
        return levels[0]
    head = ", ".join(levels[:-1])
    return f"{head} and {levels[-1]}"


def build_entry():
    """Stitch the fragments into the final one-liner."""
    parts = [
        OPENING,
        join_warnings(WARNINGS),
        PIVOT,
        DENIAL,
        PUNCHLINE,
    ]
    return "".join(parts)


def main():
    entry = build_entry()
    assert len(entry) <= LIMIT, f"entry too long: {len(entry)}"
    assert entry.endswith("."), "entry must end with a period"
    assert "at 1%" in entry, "the 1% pivot must survive assembly"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(entry + "\n")
    print(entry)
    print(f"({len(entry)} chars, limit {LIMIT})")


if __name__ == "__main__":
    main()
