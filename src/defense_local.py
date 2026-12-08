"""Defensive version: secret-dependent modulus oracle is disabled by design.

A modulus size limit alone is not a sufficient defense: CRT can reconstruct
bounded secrets from several small-modulus residues.
"""
from dataclasses import dataclass


@dataclass
class DefendedService:
    secret: int
    n: int

    def ask_remainder(self, modulus: int):
        # The secure application must not expose secret-dependent arithmetic.
        # Rejecting all oracle requests prevents both 1-query and CRT leakage.
        return {'status': 'DENIED', 'message': 'Secret-dependent oracle is unavailable'}

    def verify(self, guess: int):
        # A real authentication system must use cryptographically sound proofs,
        # credential hashing, rate limiting, etc.; this is a CTF-only sketch.
        return guess == self.secret


def main():
    service = DefendedService(secret=123456789, n=1000036000099)
    for m in [service.n, 97, 89, 83]:
        print(f'modulus={m} response={service.ask_remainder(m)}')
    assert service.ask_remainder(service.n)['status'] == 'DENIED'
    assert service.ask_remainder(97)['status'] == 'DENIED'
    print('test_status=PASS; no secret-dependent remainders returned')


if __name__ == '__main__':
    main()
