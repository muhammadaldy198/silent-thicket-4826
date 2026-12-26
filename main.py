"""Write one sentence about a morning lie to /output/entry.txt."""

import os

TEXT = (
    "I tell myself a cold shower will make me sharp, then at 7:18 "
    "I stand under it bargaining with the tap like it owes me money."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
