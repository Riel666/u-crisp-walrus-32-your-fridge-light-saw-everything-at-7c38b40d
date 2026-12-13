#!/usr/bin/env python3
"""Write one entry for "Your Fridge Light Saw Everything at 3 A.M." to /output/entry.txt.

The entry is "The Only Witness You Cannot Bribe": plain UTF-8 text under the 160-character
competition cap, no trailing newline. Python 3, standard library only,
no network.
"""

import os

ENTRY = "At 3 a.m. I lit your roommate's labeled pad thai as you ate it 'so it wouldn't spoil,' blaming the dog — I am the only witness you can't bribe."


def main():
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert ENTRY == ENTRY.strip()
    assert "\n" not in ENTRY

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
