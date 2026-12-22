"""Write the one-line excuse entry to /output/entry.txt."""

import os

ENTRY = (
    'At 9:04 I typed "haha yes" in my head, felt genuinely proud of '
    "replying, and just learned my thumbs were never informed."
)


def main() -> None:
    # Guard the bounty gate (1-200 chars, one line) before writing, so a
    # future wording tweak can never silently produce an invalid entry.
    assert "\n" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY) <= 195, f"entry length {len(ENTRY)} out of gate"
    assert len(ENTRY.encode("utf-8")) <= 195, "entry byte length out of gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(f"{ENTRY}  [{len(ENTRY)} chars, {len(ENTRY.encode('utf-8'))} bytes]")


if __name__ == "__main__":
    main()
