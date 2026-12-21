#!/usr/bin/env python3
"""Pencarian dan validasi cepat untuk Honkai Lore Atlas.

    python scripts/lore_search.py "stigmata" -k 5
    python scripts/lore_search.py --validate

Melengkapi ``scripts/lore_index.py`` (yang mengindeks tabel Markdown) dengan
pencarian teks bebas berbobot TF-IDF di seluruh berkas ``docs/*.md``.
Tanpa dependensi eksternal - cukup Python 3.9+.
"""
from __future__ import annotations

import argparse
import math
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
MIN_SECTION_CHARS = 40

TOKEN_RE = re.compile(r"[a-z0-9]+")
HEADING_RE = re.compile(r"^#{1,3}\s+(.+)$", re.M)


def tokenize(text: str) -> list[str]:
    """Pecah teks menjadi token huruf kecil/angka."""
    return TOKEN_RE.findall(text.lower())


def iter_docs() -> list[Path]:
    """Semua berkas markdown di docs/ (urut stabil)."""
    return sorted(DOCS.rglob("*.md"))


def build_sections() -> list[dict]:
    """Potong tiap berkas per heading menjadi entri {file, section, text}."""
    entries: list[dict] = []
    for path in iter_docs():
        text = path.read_text(encoding="utf-8", errors="ignore")
        rel = path.relative_to(ROOT).as_posix()
        for i, part in enumerate(re.split(r"\n(?=#{1,3} )", text)):
            part = part.strip()
            if len(part) < MIN_SECTION_CHARS:
                continue
            m = HEADING_RE.search(part)
            entries.append({
                "file": rel,
                "section": m.group(1).strip() if m else f"bagian {i + 1}",
                "text": part,
            })
    return entries


def search(query: str, k: int = 5) -> list[tuple[float, str, str]]:
    """Kembalikan [(skor, file, section)] terurut TF-IDF menurun."""
    entries = build_sections()
    if not entries:
        return []
    df: Counter[str] = Counter()
    tokenized = [Counter(tokenize(e["text"])) for e in entries]
    for counter in tokenized:
        df.update(counter.keys())

    terms = tokenize(query)
    n = len(entries)
    scored: list[tuple[float, str, str]] = []
    for entry, counter in zip(entries, tokenized):
        total = sum(counter.values()) or 1
        score = 0.0
        for term in terms:
            tf = counter.get(term, 0)
            if not tf:
                continue
            idf = math.log(1 + n / (1 + df.get(term, 0)))
            score += (tf / total) * idf
        if score > 0:
            scored.append((round(score, 6), entry["file"], entry["section"]))
    scored.sort(reverse=True)
    return scored[:k]


def validate() -> list[str]:
    """Kembalikan daftar masalah format markdown."""
    problems: list[str] = []
    for path in iter_docs():
        rel = path.relative_to(ROOT).as_posix()
        text = path.read_text(encoding="utf-8", errors="ignore")
        if not text.lstrip().startswith("#"):
            problems.append(f"{rel}: tidak diawali heading H1")
        if text.count("```") % 2:
            problems.append(f"{rel}: code fence ``` tidak berpasangan")
        for n, line in enumerate(text.splitlines(), 1):
            stripped = line.strip()
            if stripped.startswith("|") and stripped.count("|") < 2:
                problems.append(f"{rel}:{n}: baris tabel rusak -> {stripped[:40]}")
            if len(line) > 400:
                problems.append(f"{rel}:{n}: baris terlalu panjang ({len(line)} karakter)")
    return problems


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Pencarian teks lore Honkai Lore Atlas")
    parser.add_argument("query", nargs="?", help="kata kunci pencarian")
    parser.add_argument("-k", type=int, default=5, help="jumlah hasil (default 5)")
    parser.add_argument("--validate", action="store_true", help="cek format markdown, bukan mencari")
    args = parser.parse_args(argv)

    if args.validate:
        problems = validate()
        if problems:
            print(f"{len(problems)} masalah ditemukan:")
            for p in problems:
                print(" -", p)
            return 1
        print(f"OK - {len(iter_docs())} berkas markdown lolos validasi")
        return 0

    if not args.query:
        parser.error("butuh kata kunci, atau pakai --validate")
    results = search(args.query, args.k)
    if not results:
        print("Tidak ada hasil.")
        return 0
    for score, file, section in results:
        print(f"{score:.4f}  {file} · {section}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
