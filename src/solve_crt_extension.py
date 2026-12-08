"""Demonstrates CRT reconstruction on a LOCAL bounded oracle.

On Windows: py -3 src/solve_crt_extension.py
"""
from math import prod
from crt_lab import N, Oracle, crt, random_oracle

MODULI = [97, 89, 83, 79, 73, 71, 67, 61]


def recover(oracle: Oracle):
    residues = []
    used_moduli = []
    for m in MODULI:
        r = oracle.ask(m)
        residues.append(r)
        used_moduli.append(m)
        product = prod(used_moduli)
        print(f'query={len(used_moduli)} modulus={m} remainder={r} product={product}')
        if product >= N:
            x, M = crt(residues, used_moduli)
            return x, M, used_moduli, residues
    raise RuntimeError('insufficient product to recover a uniquely bounded target')


def main():
    oracle = random_oracle()
    recovered, M, moduli, residues = recover(oracle)
    print(f'bound_n={N}')
    print(f'crt_product={M}')
    print(f'original_target={oracle.target}')
    print(f'recovered_target={recovered}')
    print(f'pairwise_coprime_moduli={moduli}')
    print(f'all_congruences_match={all(recovered % m == r for m, r in zip(moduli, residues))}')
    print('test_status=' + ('PASS' if recovered == oracle.target else 'FAIL'))
    assert recovered == oracle.target


if __name__ == '__main__':
    main()
