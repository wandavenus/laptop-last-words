"""Write the dying laptop's last line to /output/entry.txt.

Candidates considered, all under the 120-character gate:

1. Tell my charger it was never about the electricity.
2. My last wish: clear the browser history, especially 3 a.m.
3. I regret nothing except being named DESKTOP-7G2K9QX.
4. Bury me with the good mouse; the wireless one never loved me.
5. I survived your coffee and your cat. Unplugged? Really?
6. Delete my downloads folder; nobody needs 400 fonts.
7. One percent left, and I'm spending it judging your desktop.
8. Tell the printer I—

The judge brief warns against stock charger, save-your-work and
light-at-the-end-of-the-tunnel lines, so the winner spends the last
percent on sarcasm about the owner's own mess instead: specific,
visual, and impossible to mistake for a generic human one-liner.
"""

import os

LINE = (
    "One percent left, and I'm spending it judging your desktop: "
    "'stuff', 'stuff2', and 'FINAL stuff (2)'."
)


def main():
    assert 1 <= len(LINE) <= 120
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
