"""Run unchanged archived source locally with an explicitly synthetic flag."""
from pathlib import Path
import subprocess, sys, tempfile, threading, queue, time
BASE = Path(__file__).resolve().parents[1]
FLAG = "LOCAL_REPRODUCTION_ONLY"

def main():
    with tempfile.TemporaryDirectory(prefix="ctf-local-") as directory:
        Path(directory, 'flag.txt').write_text(FLAG + '\n')
        proc = subprocess.Popen([sys.executable, '-u', str(BASE/'vendor/challenge1/chinese-lazy-theorem-1.py')], cwd=directory, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
        output = queue.Queue()
        def reader():
            while True:
                char = proc.stdout.read(1)
                output.put(char)
                if not char: break
        threading.Thread(target=reader, daemon=True).start()
        def until(marker):
            text = ''
            deadline = time.monotonic() + 30
            while not text.endswith(marker):
                char = output.get(timeout=max(0.001, deadline-time.monotonic()))
                if not char: raise RuntimeError('Unexpected end: ' + text)
                text += char
            return text
        def send(value):
            proc.stdin.write(str(value)+'\n'); proc.stdin.flush()
        try:
            p, q = int(until('\n')), int(until('\n'))
            until('>> '); send(1)
            until('Type your modulus here: '); send(p*q+1)
            target = int(until('\n'))
            until('>> '); send(2)
            until('Type your guess here: '); send(target)
            result = until('\n').strip()
            proc.wait(timeout=5)
            if result != FLAG or proc.returncode != 0: raise RuntimeError(result)
            print('source=unchanged official archive; execution=local; flag=synthetic')
            print(f'p_bits={p.bit_length()} q_bits={q.bit_length()}')
            print(f'n={p*q}\nmodulus={p*q+1}\nrecovered={target}')
            print('result='+result+'\nstatus=PASS')
        finally:
            if proc.poll() is None: proc.kill()
            proc.wait()
if __name__ == '__main__': main()
