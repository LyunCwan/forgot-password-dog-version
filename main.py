"""Forgot Your Password Again: the one-line excuse: one line.

Push v3 after round2 236/2,025, final 29 Dec 03:00 WIB: cat/hamster/bank list tightened to renamed-pet, lied-about-year, third-version escalation, punch last.
"""

import os

TEXT = 'Past Me used my first pet plus the year — then renamed the pet, lied about the year, and gave the bank a third version.'
# gate: one line, verified locally 119/140 chars


def main() -> None:
    assert 1 <= len(TEXT) <= 140, len(TEXT)
    assert "\n" not in TEXT
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
