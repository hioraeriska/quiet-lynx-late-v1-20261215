"""Entry writer for the running-late one-liner.

The joke lands in three beats: a book drop swallows the keys at a
precise minute, a librarian fishes them back with an improbable tool,
then treats the narrator like an overdue item and fines him for it.
Keeping the stamp and the small fine makes the reversal feel official
rather than merely silly, which is the part worth preserving here.
"""

import os

LINE = (
    "The library book drop ate my keys at 7:51, Ms. Ortiz fished them out "
    "with a bookmark, stamped my hand, and fined me 40 cents for returning "
    "myself late."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
