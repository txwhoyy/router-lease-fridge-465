"""Router lease excuse entry for make.fun #465.

Writes the one-line excuse a Wi-Fi router gives for dropping a call
to /output/entry.txt, exactly as the program/v1 harness expects.
"""

import os

ENTRY = (
    "I dropped you at 2:47 a.m. because your DHCP lease expired "
    "mid-sentence and I gave your IP to the fridge; it's been "
    "nodding along ever since."
)


def main() -> None:
    # Guard the 160-character gate locally so a future wording tweak
    # can never silently ship an invalid, unjudged entry.
    assert 1 <= len(ENTRY) <= 160, f"entry is {len(ENTRY)} characters"
    assert "\n" not in ENTRY, "entry must stay on one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
