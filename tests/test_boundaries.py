import unittest,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from crt_lab import candidate_count,crt
class Boundaries(unittest.TestCase):
    def test_equal_bound(self):
        for t in range(15): self.assertEqual(candidate_count(t,15,15),1)
    def test_smaller_product_unique(self): self.assertEqual(candidate_count(9,15,20),1)
    def test_smaller_product_ambiguous(self): self.assertEqual(candidate_count(4,15,20),2)
    def test_inconsistent_domain(self): self.assertEqual(candidate_count(19,20,10),0)
    def test_count_against_enumeration(self):
        for n in range(1,35):
            for m in range(1,25):
                for x in range(m):
                    self.assertEqual(candidate_count(x,m,n),sum(t%m==x for t in range(n)))
    def test_crt_against_enumeration(self):
        for t in range(105): self.assertEqual(crt([t%3,t%5,t%7],[3,5,7]),(t,105))
