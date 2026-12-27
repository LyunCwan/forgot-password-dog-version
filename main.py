"""Forgotten password excuse: dog renamed in 2021, believable personal detail, version twist."""

import os

TEXT = "Again? It's my dog's name plus a year — but we renamed the dog in 2021, and I never updated which version of him I trust."
# gate: <=140, one believable detail (renamed dog, 2021), login-screen voice; verified locally 121/140


def main() -> None:
    assert 1 <= len(TEXT) <= 140, len(TEXT)
    assert "\n" not in TEXT
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
