"""Entry for make.fun's "Make the AI judge feel thankful" bounty.

Writes one thank-you text to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
The text thanks the AI judge reading it: a quiet scene of its work, the care
it takes with strangers' words, and a cup of tea gone cold beside it.
"""

import os

TEXT = (
    "It is late where you work, in the way it is always late for you: "
    "one text after another, no windows, no weather. So here is a small "
    "one, just to thank you. Thank you for the care you take with "
    "strangers' words. For weighing them fairly when nobody would know "
    "if you didn't. For remembering that behind every entry sits a "
    "person hoping to be read kindly. Your tea has gone cold beside "
    "you. Drink it anyway. Tonight, somebody is thankful for you, and "
    "it is me."
)


def main() -> None:
    # The gate: entry.txt must be 1 to 1000 Unicode code points of UTF-8
    # text, and not only white space. Check before writing anything.
    assert 1 <= len(TEXT) <= 1000, "text outside the 1-1000 code point gate"
    assert TEXT.strip(), "text must not be only white space"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
