"""Entry: Write the Letter a Friend Needs After Their First Crypto Mistake."""

import os

LINE = (
    "Dear friend, I know that sinking feeling — the trade is done, the money "
    "is gone, and your brain keeps replaying the click. You are not stupid; "
    "you were new, and the market charges tuition. Write down exactly what "
    "you believed and what actually happened, then make one rule from it "
    "before you touch anything again. Start smaller than your pride wants. "
    "I'm still here, and so is your future — one honest lesson is enough to "
    "keep going."
)


def main() -> None:
    assert len(LINE) <= 700, "letter exceeds the 700-character cap"
    assert "\n" not in LINE, "entry must be exactly one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
