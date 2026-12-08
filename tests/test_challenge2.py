import unittest, sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from challenge2_math import candidates,recover_class
from solve_challenge2_local import solve

class Challenge2Math(unittest.TestCase):
    def test_exhaustive_official_domain_small_primes(self):
        p,q=7,11
        for x in range(1,30*p*q+1):
            with self.subTest(x=x):
                got=candidates(p,q,x%p,x%q)
                expected=[v for v in range(1,30*p*q+1) if v%p==x%p and v%q==x%q]
                self.assertEqual(got,expected)
    def test_zero_class_starts_at_pq(self):
        self.assertEqual(candidates(7,11,0,0)[0],77)
    def test_zero_class_includes_upper_endpoint(self):
        self.assertEqual(candidates(7,11,0,0)[-1],2310)
    def test_old_range_misses_upper_endpoint(self):
        self.assertNotIn(2310,[i*77 for i in range(30)])
        self.assertIn(2310,candidates(7,11,0,0))
    def test_reverse_modulus_order(self):
        self.assertEqual(candidates(7,11,3,5),candidates(11,7,5,3))
    def test_invalid_residue(self):
        for rp,rq in [(-1,0),(7,0),(0,11)]:
            with self.assertRaises(ValueError):candidates(7,11,rp,rq)
    def test_non_coprime_rejected(self):
        with self.assertRaises(ValueError):candidates(7,7,0,0)
    def test_large_integers(self):
        p=(1<<127)-1;q=(1<<61)-1;x=30*p*q-1
        self.assertIn(x,candidates(p,q,x%p,x%q))

class Challenge2OfficialIntegration(unittest.TestCase):
    def test_original_random_source(self):
        r=solve(verbose=False)
        self.assertEqual(r['status'],'PASS');self.assertTrue(r['all_congruences_match'])
        self.assertLessEqual(r['guesses_used'],30)
    def test_fixture_one(self):
        r=solve('1',False);self.assertEqual(r['recovered_target'],1)
    def test_fixture_pq(self):
        r=solve('n//30',False);self.assertEqual(r['crt_representative'],0)
        self.assertEqual(r['guesses_used'],1)
    def test_fixture_upper_endpoint(self):
        r=solve('n',False);self.assertEqual(r['crt_representative'],0)
        self.assertEqual(r['guesses_used'],30)

if __name__=='__main__':unittest.main()
