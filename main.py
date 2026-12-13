"""Wallet Yelp review entry: writes the one line to entry.txt."""

import os

ENTRY = (
    "★☆☆☆☆ Would not be emptied again: he renews a meditation app he "
    "opened once in March, then spends $38 on 2 a.m. 'emergency' snacks "
    "and stuffs me with the receipts."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
