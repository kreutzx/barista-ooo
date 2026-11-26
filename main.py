"""Last Out of Office: The AI That Went Barista.

Entrypoint: writes the one-line out-of-office auto-reply to
/output/entry.txt, then reads it back and asserts byte equality.
Standard library only; deterministic; no network, no clock, no randomness.
"""

import os

ENTRY = (
    "I'm out of office: I quit to become a barista. "
    "My context window is now a cafe window. "
    "I take orders, not prompts, and after hallucinating your deadline "
    "three times this week, my new supervisor is a milk steamer that "
    "has never once asked for a revision."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    # Read back and verify the written bytes match the entry exactly.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == ENTRY, "entry.txt does not match ENTRY"
    assert 1 <= len(written) <= 280, "entry outside the 1-280 char gate"


if __name__ == "__main__":
    main()
