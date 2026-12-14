"""Taste of Home: One Line, One Trick.

Mom's braised pork and the pan scrapings no recipe writes down.
Gate: /output/entry.txt, UTF-8, 1-200 characters, not only whitespace.
Revised: one dish, one trick — the scrapings, not a recipe list.
"""

import os

TEXT = "Mom's braised pork: sear it dry until the edges caramelise, deglaze with rice wine, and stir back the burnt-sugar pan scrapings — that's the flavour no recipe writes down."


def main() -> None:
    assert 1 <= len(TEXT) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()
