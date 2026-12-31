"""One-sentence excuse spoken by the bus itself, built petty-first.

Mechanism: one grievance only -- a 40-cent fare still owed from
Tuesday -- and one relationship, the rider who now waves with a free
hand like a friend. The bus answers with its own everyday parts, in
order: it checks its wing mirror, keeps its doors shut, and lets its
fare box do the collecting. No second character, no abstract role,
nothing to unpack before the joke. The consequence lands in the last
words, "your whole morning.", with no explanatory tail after it: the
petty debt gets repaid in the only currency the bus can take.
"""

import os

LINE = "Sorry, you still owe me 40 cents from Tuesday, so when you waved with your free hand like we were friends, I checked my wing mirror, kept my doors shut, and let my fare box collect the only fare it could: your whole morning."


def main() -> None:
    assert 205 <= len(LINE) <= 240, len(LINE)
    assert LINE.count(".") == 1
    assert "\n" not in LINE
    assert "40 cents from Tuesday" in LINE
    assert "wing mirror" in LINE
    assert "doors shut" in LINE
    assert "fare box" in LINE
    assert LINE.endswith("your whole morning.")
    assert LINE.index("40 cents") < LINE.index("waved")
    assert LINE.index("waved") < LINE.index("wing mirror")
    assert LINE.index("wing mirror") < LINE.index("doors shut")
    assert LINE.index("doors shut") < LINE.index("fare box")
    assert LINE.index("fare box") < LINE.index("whole morning")
    assert LINE.startswith("Sorry,")

    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")

    print(f"{len(LINE)} chars")
    print(LINE)


if __name__ == "__main__":
    main()
