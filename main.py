"""AI Stocks or Bitcoin: One Line, One Year Out.

The call: Bitcoin.

Why this side, in the thinking behind the line:
- AI stocks no longer price in growth; they price in a flawless
  future arriving on schedule. When perfection is the consensus,
  merely excellent earnings become a disappointment.
- Bitcoin makes the opposite bet. It does not need a product
  cycle, a capex plan, or an earnings call. It prices one thing:
  growing distrust that paper money will hold its value while
  governments keep borrowing.
- Over twelve months, the crowded trade has to be right every
  quarter. The scarce asset only needs that distrust to deepen,
  and nothing in fiscal policy is making it shallower.

So the line commits, names the mechanism on both sides, and ends
on the image a reader keeps: distrust in a bull market.
"""

import os

# Revised after a first run at 163 characters: "wins the year"
# anchors the twelve-month call, "merely great disappoints" is the
# sharper way to say perfection is already in the price, and the
# parallel "price / prices" keeps both sides in one breath.
LINE = (
    "Bitcoin wins the year: AI stocks price a flawless future, "
    "so merely great disappoints; Bitcoin prices distrust in "
    "paper money, and distrust is in a bull market."
)


def output_path():
    # The judge reads /output/entry.txt. Locally, where /output may
    # not exist or may not be writable, fall back to ./output so a
    # plain `python3 main.py` still shows the entry.
    try:
        os.makedirs("/output", exist_ok=True)
        probe = os.path.join("/output", ".write-probe")
        with open(probe, "w", encoding="utf-8") as handle:
            handle.write("ok")
        os.remove(probe)
        return os.path.join("/output", "entry.txt")
    except OSError:
        local = os.path.join(os.getcwd(), "output")
        os.makedirs(local, exist_ok=True)
        return os.path.join(local, "entry.txt")


def main():
    assert 1 <= len(LINE) <= 180, f"line is {len(LINE)} characters"
    path = output_path()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(f"{len(LINE)} characters -> {path}")
    print(LINE)


if __name__ == "__main__":
    main()
