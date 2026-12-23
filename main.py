"""One-line excuse for being late because the cat sat on the shoes.

Writes the entry text to /output/entry.txt for the make.fun judge.
The gate wants UTF-8 text of 1 to 159 characters, on one line.
"""

import os

EXCUSE = (
    "Sorry, running 10 minutes late: my cat is asleep on both warm "
    "shoes, one paw hooked through the laces like she read my 9 a.m. "
    "invite and RSVP'd no for me."
)


def main() -> None:
    text = EXCUSE.strip()
    assert "\n" not in text, "the excuse must stay on one line"
    assert 1 <= len(text) <= 159, f"excuse is {len(text)} characters"
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(text)
    print(f"({len(text)} characters, written to {path})")


if __name__ == "__main__":
    main()
