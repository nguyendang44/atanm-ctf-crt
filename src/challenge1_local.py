"""Independent LOCAL reproduction of LA CTF 2023 chinese-lazy-theorem-1.

Educational use only. Based on the publicly described game, not the official handout.
Does not use or expose a real competition flag.
"""
from secrets import randbelow

P = 1_000_003
Q = 1_000_033
N = P * Q
TARGET = 1 + randbelow(N)  # same inclusive [1, n] range as original
DEMO_FLAG = "DEMO_ONLY_NOT_AN_OFFICIAL_FLAG"


def residue(target: int, modulus: int) -> int:
    if modulus <= 0:
        raise ValueError("modulus must be positive")
    return target % modulus


def main():
    print(P, flush=True)
    print(Q, flush=True)
    print('I will answer ONE modulus question.', flush=True)
    used_oracle = False
    while True:
        print('What do you want?', flush=True)
        print('1: Ask for a modulus', flush=True)
        print('2: Guess my number', flush=True)
        print('3: Exit', flush=True)
        print('>>', flush=True)
        response = input().strip()
        if response == '1':
            if used_oracle:
                print('too lazy', flush=True)
            else:
                print('Type your modulus here:', flush=True)
                modulus = int(input().strip())
                if modulus <= 0:
                    print('something positive pls', flush=True)
                else:
                    used_oracle = True
                    print(residue(TARGET, modulus), flush=True)
        elif response == '2':
            print('Type your guess here:', flush=True)
            guess = int(input().strip())
            print(DEMO_FLAG if guess == TARGET else 'nope', flush=True)
            break
        else:
            print('bye', flush=True)
            break


if __name__ == '__main__':
    main()
