"""CRT candidates for the official domain 1 <= x <= 30*p*q."""
from math import gcd

def recover_class(p, q, rp, rq):
    if p <= 1 or q <= 1 or gcd(p, q) != 1:
        raise ValueError("Moduli must be > 1 and coprime")
    if not (0 <= rp < p and 0 <= rq < q):
        raise ValueError("Residues outside canonical ranges")
    return (rp + p * (((rq-rp)*pow(p, -1, q)) % q)) % (p*q)

def candidates(p, q, rp, rq):
    x0 = recover_class(p, q, rp, rq)
    step = p*q
    first = x0 if x0 else step
    return [first+i*step for i in range(30)]
