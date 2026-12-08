"""Original LOCAL extension: a bounded-modulus, multi-query oracle.

Not claimed to be the exact LA CTF 2023 chinese-lazy-theorem-2 source.
This reproduces the mathematical CRT information-leak mechanism.
"""
from dataclasses import dataclass
from secrets import randbelow

P = 1_000_003
Q = 1_000_033
N = P * Q
MAX_MODULUS = 97


@dataclass
class Oracle:
    target: int
    queries: int = 0
    limit: int = 8

    def ask(self, modulus: int) -> int:
        if not 2 <= modulus <= MAX_MODULUS:
            raise ValueError(f'modulus must be in [2, {MAX_MODULUS}]')
        if self.queries >= self.limit:
            raise RuntimeError('query limit exceeded')
        self.queries += 1
        return self.target % modulus


def random_oracle():
    return Oracle(target=randbelow(N))  # target in [0, n)


def crt(residues: list[int], moduli: list[int]) -> tuple[int, int]:
    """Return x modulo product M for pairwise coprime moduli."""
    from math import gcd, prod
    if not moduli or len(residues) != len(moduli):
        raise ValueError('Need equally sized non-empty moduli/residues lists')
    if any(m <= 1 for m in moduli):
        raise ValueError('Each modulus must exceed 1')
    for i, mi in enumerate(moduli):
        for mj in moduli[i+1:]:
            if gcd(mi, mj) != 1:
                raise ValueError('Moduli must be pairwise coprime')
    M = prod(moduli)
    x = sum((r % m) * (M // m) * pow(M // m, -1, m)
            for r, m in zip(residues, moduli)) % M
    return x, M


def candidate_count(x: int, modulus: int, bound: int) -> int:
    """Count values t in [0, bound) congruent to x modulo modulus."""
    if modulus <= 0 or bound <= 0:
        raise ValueError('modulus and bound must be positive')
    x %= modulus
    return 0 if x >= bound else 1 + (bound - 1 - x) // modulus
