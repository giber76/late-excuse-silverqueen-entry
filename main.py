"""Write the one-line excuse for being late to the output file."""

import os

LINE = (
    "Sorry I'm late \u2014 I caught the right bus in the wrong direction "
    "and didn't realise until my own stop came back to greet me."
)


def main() -> None:
    # The gate accepts 1 to 140 characters of UTF-8 text on one line.
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert "\n" not in LINE
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
