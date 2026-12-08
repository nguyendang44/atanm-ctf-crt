"""Replay the original-style challenge-1 protocol against the LOCAL Python reproduction.

On Windows: py -3 src/solve_challenge1.py
This script does not connect to public servers.
"""
from pathlib import Path
import subprocess
import sys


HERE = Path(__file__).resolve().parent


def read_until(stream, marker: str) -> list[str]:
    lines = []
    while True:
        line = stream.readline()
        if not line:
            raise RuntimeError(f'Process ended before marker: {marker!r}. Seen: {lines!r}')
        line = line.rstrip('\r\n')
        lines.append(line)
        if line.strip() == marker:
            return lines


def send(proc, value):
    proc.stdin.write(f'{value}\n')
    proc.stdin.flush()


def main():
    cmd = [sys.executable, '-u', str(HERE / 'challenge1_local.py')]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                            stderr=subprocess.PIPE, text=True, bufsize=1)
    try:
        p = int(proc.stdout.readline().strip())
        q = int(proc.stdout.readline().strip())
        n = p * q
        read_until(proc.stdout, '>>')
        send(proc, 1)
        read_until(proc.stdout, 'Type your modulus here:')
        send(proc, n + 1)
        oracle_reply = read_until(proc.stdout, '>>')
        number_lines = [line for line in oracle_reply if line.isdigit()]
        if len(number_lines) != 1:
            raise RuntimeError(f'Unable to parse oracle output: {oracle_reply}')
        target = int(number_lines[0])
        send(proc, 2)
        read_until(proc.stdout, 'Type your guess here:')
        send(proc, target)
        result = proc.stdout.readline().strip()
        proc.wait(timeout=5)
        assert result == 'DEMO_ONLY_NOT_AN_OFFICIAL_FLAG', result
        print('challenge=chinese-lazy-theorem-1 (independent local simulation)')
        print(f'p={p}')
        print(f'q={q}')
        print(f'n=p*q={n}')
        print(f'oracle_modulus={n+1}')
        print(f'oracle_remainder={target}')
        print('reason: target is in [1,n] and n+1 > target, so target % (n+1) == target.')
        print('test_status=PASS')
        print(f'output={result}')
    finally:
        if proc.poll() is None:
            proc.kill()
            proc.wait()


if __name__ == '__main__':
    main()
