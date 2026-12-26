"""Write one sentence about a morning lie to /output/entry.txt."""

import os

TEXT = (
    "I tell myself one glove is better than none, then at 8:18 I keep "
    "the bare hand in my pocket like it's being punished."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
