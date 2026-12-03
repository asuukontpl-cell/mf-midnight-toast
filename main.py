"""make.fun entry: a one-slice midnight toast recipe.

The program writes exactly one toast recipe to <output dir>/entry.txt
and nothing else. The recipe is a fixed string: deterministic by
design, no network, no randomness, no input read. The output
directory is $MAKEFUN_OUTPUT_DIR, falling back to /output (the
grader's container).

The recipe: one thick slice of sourdough plus four ordinary pantry
ingredients (peanut butter, honey, chilli flakes, flaky salt), with
ordered steps a first-time cook can follow in four minutes.
"""

import os

TEXT = "Midnight toast: one thick slice of sourdough, toasted dark at the edges. Spread 2 tablespoons of crunchy peanut butter edge to edge while it is still hot, so it melts into the crumb. Drizzle 1 teaspoon of honey in a slow zigzag, scatter a pinch of chilli flakes and flaky salt, then press once with the back of a spoon. Sweet, salty, warm, and just fiery enough to keep you awake. Ready in four minutes, no pan, no mess."


def write_entry(text: str, output_dir: str) -> str:
    """Write one entry text to <output_dir>/entry.txt; return its path."""
    if not text.strip():
        raise SystemExit("entry text must not be blank")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    return path


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(TEXT, output_dir)


if __name__ == "__main__":
    main()
