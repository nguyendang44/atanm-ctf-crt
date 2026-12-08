from pathlib import Path
import subprocess,sys,platform,datetime,json
b=Path(__file__).resolve().parent
logs=b/'logs'; logs.mkdir(exist_ok=True)
(logs/'environment.json').write_text(json.dumps(dict(time=datetime.datetime.now(datetime.timezone.utc).isoformat(),python=sys.version,platform=platform.platform()),indent=2))
jobs=[('01_official', ['src/solve_official_local.py']),('02_simulation',['src/solve_challenge1.py']),('03_crt',['src/solve_crt_extension.py']),('04_defense',['src/defense_local.py']),('05_matrix',['src/experiment_matrix.py']),('06_tests',['-m','unittest','discover','-s','tests','-v'])]
jobs.append(('07_challenge2', ['src/solve_challenge2_local.py']))
for name,args in jobs:
    try: r=subprocess.run([sys.executable,*args],cwd=b,text=True,capture_output=True,timeout=120)
    except subprocess.TimeoutExpired: raise SystemExit(name+': TIMEOUT')
    (logs/(name+'.txt')).write_text(r.stdout+'\n'+r.stderr,encoding='utf-8')
    print(name+': exit_code='+str(r.returncode))
    if r.returncode: print(r.stdout+r.stderr);sys.exit(r.returncode)
print('ALL_EXPERIMENTS_PASSED')
