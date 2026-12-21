"""Uji untuk scripts/lore_search.py - jalankan: python -m unittest discover tests"""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import lore_search as ls  # noqa: E402


class TokenizeTest(unittest.TestCase):
    def test_lowercase_dan_tanda_baca(self):
        self.assertEqual(ls.tokenize("Herrscher of Reason!"), ["herrscher", "of", "reason"])

    def test_kosong(self):
        self.assertEqual(ls.tokenize("---"), [])


class SearchTest(unittest.TestCase):
    def test_hasil_terurut_dan_dibatasi(self):
        results = ls.search("stigmata", k=3)
        self.assertLessEqual(len(results), 3)
        scores = [r[0] for r in results]
        self.assertEqual(scores, sorted(scores, reverse=True))
        for score, file, section in results:
            self.assertGreater(score, 0)
            self.assertTrue(file.startswith("docs/"))
            self.assertTrue(section)

    def test_query_tanpa_arti_tidak_menghasilkan(self):
        self.assertEqual(ls.search("zzzzqqqq"), [])


class ValidateTest(unittest.TestCase):
    def test_validasi_mengembalikan_list(self):
        problems = ls.validate()
        self.assertIsInstance(problems, list)
        for p in problems:
            self.assertIsInstance(p, str)


if __name__ == "__main__":
    unittest.main()
