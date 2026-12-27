import os

# One sentence, <=200 chars: bread, cheese blend, fat outside,
# low-and-slow timing, and one memorable trick (rack rest).
LINE = (
    "Spread 1 tsp mayo outside each of 2 thick sourdough slices, fill to "
    "the edges with 1 oz each grated sharp cheddar and Gruyère, fry dry "
    "medium-low 3 min a side, cover last min, rest 1 min on a rack."
)


def main():
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert LINE.count(".") == 1 and LINE.endswith(".")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
