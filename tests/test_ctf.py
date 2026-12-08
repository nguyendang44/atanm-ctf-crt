"""Run with: py -3 -m unittest discover -s tests -v"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
import unittest
from math import prod
from challenge1_local import N, residue
from crt_lab import Oracle, crt
from defense_local import DefendedService


class TestCTF(unittest.TestCase):
    def test_challenge1_target_below_n(self):
        self.assertEqual(residue(123456789, N), 123456789)

    def test_challenge1_target_equals_n_edge_case(self):
        self.assertEqual(residue(N, N), 0)
        self.assertEqual(residue(N, N + 1), N)

    def test_challenge1_invalid_modulus(self):
        with self.assertRaises(ValueError): residue(500, 0)

    def test_crt_classic(self):
        self.assertEqual(crt([2, 3, 2], [3, 5, 7]), (23, 105))

    def test_crt_handles_large_secret(self):
        x = 123456789012
        moduli = [97, 89, 83, 79, 73, 71]
        self.assertGreater(prod(moduli), x)
        self.assertEqual(crt([x % m for m in moduli], moduli)[0], x)

    def test_crt_rejects_non_coprime(self):
        with self.assertRaises(ValueError): crt([1, 1], [6, 9])

    def test_oracle_modulus_rejection(self):
        service = Oracle(123)
        with self.assertRaises(ValueError): service.ask(98)
        self.assertEqual(service.queries, 0)

    def test_oracle_query_limit(self):
        service = Oracle(123, limit=1)
        service.ask(97)
        with self.assertRaises(RuntimeError): service.ask(89)

    def test_crt_not_unique_when_product_below_range(self):
        residues = [20 % 3, 20 % 5]
        x, M = crt(residues, [3, 5])
        self.assertEqual(x, 5)
        self.assertEqual(M, 15)
        self.assertEqual(20 % M, x)

    def test_defense_rejects_all_secret_oracle_queries(self):
        service = DefendedService(secret=123456, n=1000036000099)
        self.assertEqual(service.ask_remainder(97)['status'], 'DENIED')
        self.assertEqual(service.ask_remainder(service.n)['status'], 'DENIED')


if __name__ == '__main__':
    unittest.main()
