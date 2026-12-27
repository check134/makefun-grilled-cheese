import os

LINE = (
    "Thinly mayo two sourdough outsides, dust with Parmesan for a lacy crust, "
    "fill with 1/4 cup each grated sharp cheddar and Gruyere, cook in a dry "
    "skillet on medium-low 4 minutes a side, rest 1 minute."
)


def main():
    assert "\n" not in LINE
    assert len(LINE) <= 200, len(LINE)
    out = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
