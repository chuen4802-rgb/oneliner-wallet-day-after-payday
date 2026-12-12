"""Write the wallet's one honest line to /output/entry.txt."""

import os

LINE = (
    "Yesterday payday made me feel rich; today, after a $640 emergency vet "
    "bill because the cat ate a $3 hair tie, I'm holding $8.74 — I'm not "
    "a wallet, I'm a receipt folder."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, f"line must be 1-200 characters, got {len(LINE)}"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    assert LINE.strip(), "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(f"wrote /output/entry.txt ({len(LINE)} characters)")


if __name__ == "__main__":
    main()
