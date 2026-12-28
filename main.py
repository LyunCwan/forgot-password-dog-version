"""Push v2 after 675/1,380: renamed-dog swapped for cat/hamster/bank-lie escalation, punch last."""

import os

TEXT = "It's my first pet's name plus the year — I just can't remember if Past Me used the cat, the hamster, or the lie I told the bank."
# gate: one line, verified locally 128/140 chars


def main() -> None:
    assert 1 <= len(TEXT) <= 140, len(TEXT)
    assert "\n" not in TEXT
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
