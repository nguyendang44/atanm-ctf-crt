"""Local-only solver against byte-identical LA CTF source, synthetic flag."""
from pathlib import Path
import subprocess, sys, tempfile, threading, queue, time, json, argparse, hashlib
from challenge2_math import candidates, recover_class
BASE = Path(__file__).resolve().parents[1]
SOURCE = BASE / 'vendor/challenge2/chinese-lazy-theorem-2.py'
FLAG = 'LOCAL_CHALLENGE2_REPRODUCTION_ONLY'

def solve(fixture=None, verbose=True):
    with tempfile.TemporaryDirectory(prefix='ctf-ch2-') as directory:
        Path(directory, 'flag.txt').write_text(FLAG+'\n', encoding='utf-8')
        command = [sys.executable, '-u', str(SOURCE)]
        if fixture is not None:
            # Controlled integration fixture: preserve source bytes, inject RNG only.
            launcher = Path(directory, 'fixture.py')
            launcher.write_text("import runpy, sys\nfrom Crypto.Random import random\n"
                + "random.randint = lambda a, n: " + fixture + "\n"
                + "runpy.run_path(sys.argv[1], run_name='__main__')\n", encoding='utf-8')
            command = [sys.executable, '-u', str(launcher), str(SOURCE)]
        proc = subprocess.Popen(command, cwd=directory, stdin=subprocess.PIPE,
            stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
        out = queue.Queue()
        def reader():
            while True:
                char = proc.stdout.read(1); out.put(char)
                if not char: break
        worker = threading.Thread(target=reader, daemon=True); worker.start()
        def until(marker):
            text=''; deadline=time.monotonic()+60
            while not text.endswith(marker):
                try: char=out.get(timeout=max(.001,deadline-time.monotonic()))
                except queue.Empty: raise RuntimeError('Timeout waiting for '+repr(marker))
                if not char: raise RuntimeError('Unexpected EOF: '+text)
                text += char
            return text
        def send(value):
            proc.stdin.write(str(value)+'\n');proc.stdin.flush()
        try:
            p,q=int(until('\n')),int(until('\n'))
            if p==q: raise RuntimeError('Rare equal primes: CRT requires distinct primes; start a new local run')
            residues=[]
            for m in (p,q):
                until('>> ');send(1);until('Type your modulus here: ');send(m)
                residues.append(int(until('\n')))
            guesses=candidates(p,q,*residues)
            until('>> ');send(2)
            for i,guess in enumerate(guesses,1):
                until('Type your guess here: ');send(guess)
                response=until('\n').strip()
                if response==FLAG: break
                if response!='nope': raise RuntimeError('Unexpected response: '+response)
            else: raise RuntimeError('All 30 guesses rejected')
            proc.wait(timeout=5)
            if proc.returncode!=0: raise RuntimeError('Challenge exited abnormally')
            result=dict(source='unchanged official archive', execution='local',flag='synthetic',
                mode='random_original' if fixture is None else 'controlled_rng_fixture',
                source_sha256=hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
                p_bits=p.bit_length(),q_bits=q.bit_length(),oracle_queries=2,
                domain='1 <= x <= 30*p*q',crt_representative=recover_class(p,q,*residues),
                candidate_count=len(guesses),guesses_used=i,recovered_target=guess,
                all_congruences_match=(guess%p==residues[0] and guess%q==residues[1]),
                result=response,status='PASS')
            if verbose:
                for key,value in result.items(): print(f'{key}={value}')
                logs=BASE/'logs';logs.mkdir(exist_ok=True)
                (logs/'challenge2_latest.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
            return result
        finally:
            if proc.poll() is None:proc.kill()
            proc.wait();worker.join(timeout=2)
            proc.stdin.close();proc.stdout.close()

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--boundary', choices=['one','pq','upper'],help='Controlled RNG fixture, not an unchanged random run')
    args=parser.parse_args()
    expressions={'one':'1','pq':'n//30','upper':'n'}
    solve(expressions.get(args.boundary))
