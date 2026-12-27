"""Alarm clock excuse note entry.

Writes one funny line, in the clock's own voice, to /output/entry.txt.
Gate: UTF-8 text, 1 to 200 characters, single line.
"""

# Champion after a 32-candidate audit: grievance ledger with exact counts,
# the clock owning the blame, and an irreversible status reversal as punch.
NOTE = (
    "Dear HR: 391 mornings, 3,204 snoozes, zero thanks. "
    "I let Sam sleep; his intern presented, got promoted, "
    "and now signs his timesheets. -His Alarm"
)


def validate(note):
    """Check the sealed gate: 1..200 characters, one non-blank line."""
    if not 1 <= len(note) <= 200:
        raise ValueError("note length outside 1..200")
    if "\n" in note or "\r" in note:
        raise ValueError("note must be one line")
    if not note.strip():
        raise ValueError("note must not be blank")
    return note


def main():
    import os

    note = validate(NOTE)
    # Create the output directory if needed; never remove it (grader mount).
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(note)
    print(len(note))


if __name__ == "__main__":
    main()
