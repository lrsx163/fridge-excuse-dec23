"""Deleted Footage, Still No Cake.

Entry for The 2 AM Fridge Excuse (make.fun): one line, at most
15 words, written to /output/entry.txt within the 1-100 character gate.
The fridge speaks as an accomplice, not a bystander.
"""

import os

ENTRY = (
    "I deleted your 2 a.m. snack-raid footage. "
    "You're welcome; the cake's not coming back."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
