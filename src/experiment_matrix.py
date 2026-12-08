"""Deterministic measurements; target used only by oracle and final validation."""
from pathlib import Path
import csv
from crt_lab import Oracle, crt, N, candidate_count
from defense_local import DefendedService
MODULI = [97,89,83,79,73,71,67]

def main():
    rows = []
    for target in [0,5,97,929576686875,N-1]:
        oracle = Oracle(target)
        residues = []
        for k,m in enumerate(MODULI,1):
            residues.append(oracle.ask(m))
            x,M = crt(residues,MODULI[:k])
            count = candidate_count(x,M,N)
            if (target-x)%M or not count: raise AssertionError('inconsistent')
            if count == 1 and x != target: raise AssertionError('false recovery')
            rows.append(dict(target=target,queries=k,modulus=m,remainder=residues[-1],product=M,representative=x,candidates=count,unique=count==1))
            print(f'target={target} queries={k} M={M} candidates={count} unique={count==1}')
    out = Path(__file__).resolve().parents[1]/'results'
    out.mkdir(exist_ok=True)
    with (out/'crt_candidates.csv').open('w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=rows[0].keys());w.writeheader();w.writerows(rows)
    limited=Oracle(929576686875,limit=6)
    residues=[limited.ask(m) for m in MODULI[:6]]
    x,M=crt(residues,MODULI[:6])
    print('six_query_candidate_count='+str(candidate_count(x,M,N)))
    try: limited.ask(67)
    except RuntimeError: print('seventh_query=BLOCKED')
    else: raise AssertionError('limit failed')
    print('small_secret_residue='+str(Oracle(5).ask(97)))
    print('NOTE: true target 5 equals residue; observer still has multiple candidates in [0,N).')
    print('disabled_oracle='+str(DefendedService(5,N).ask_remainder(97)))
    print('M=N example: '+str(candidate_count(14,15,15)))
    print('M<N but unique example: '+str(candidate_count(9,15,20)))
    print('status=PASS; 35 measurements')
if __name__=='__main__': main()
