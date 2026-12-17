"""Bangun indeks entri lore dari tabel Markdown.

Format baris yang dikenali:
    | Era | Kejadian | Tokoh | Sumber |
"""
import re
import sys
from collections import Counter

BARIS_TABEL = re.compile(r"^\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|")


def baca_entri(path):
    entri = []
    with open(path, encoding="utf-8") as fh:
        for nomor, baris in enumerate(fh, 1):
            match = BARIS_TABEL.match(baris.strip())
            if not match:
                continue
            era, kejadian, tokoh, sumber = (m.strip() for m in match.groups())
            if era.lower() == "era" or set(era) <= {"-", ":"}:
                continue  # header / pemisah tabel
            entri.append(
                {"baris": nomor, "era": era, "kejadian": kejadian, "tokoh": tokoh, "sumber": sumber}
            )
    return entri


def ringkas(entri):
    print(f"Total entri : {len(entri)}")
    print(f"Tanpa sumber: {sum(1 for e in entri if not e['sumber'])}")
    print("\nEntri per era:")
    for era, jumlah in Counter(e["era"] for e in entri).most_common():
        print(f"  {era:24} {jumlah}")


def main():
    if len(sys.argv) < 2:
        print("Pakai: python scripts/lore_index.py docs/timeline.md")
        return
    ringkas(baca_entri(sys.argv[1]))


if __name__ == "__main__":
    main()
