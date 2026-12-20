"""The funniest text your dog would send you.

One line, from the dog, with a legal problem and a cheese demand.
The joke is the reversal: the chaser is now the one legally restrained.
"""

import os

LINE = (
    "Per my last bark, the squirrel filed a restraining order "
    "against ME. Bring bail money and the good cheese, not the diet kind."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"entry.txt must be 1-160 chars, got {len(LINE)}"
    assert "\n" not in LINE and "\r" not in LINE, "entry.txt must be a single line"

    candidates = ["/output/entry.txt", "output/entry.txt", "entry.txt"]
    written = []
    for path in candidates:
        try:
            directory = os.path.dirname(path)
            if directory:
                os.makedirs(directory, exist_ok=True)
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(LINE + "\n")
            written.append(path)
        except OSError:
            continue
    assert written, "could not write entry.txt anywhere"
    print(LINE)
    print(f"{len(LINE)} chars -> {', '.join(written)}")


if __name__ == "__main__":
    main()
