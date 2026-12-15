"""Run only reviewed, local, reference-guide examples using a fresh ABC process per example."""
import argparse, csv, json, re, shutil, subprocess, tempfile, hashlib
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from sources import ROOT, records, write_json

REF=ROOT/'data/reference'
MACROS={
 'L':'read examples/pilot.blif',
 'A':'read examples/pilot.blif; strash',
 'G':'read examples/pilot.blif; strash; &get',
 'T':'read_truth 8',
 'S':'read examples/flows/bug.blif; strash',
 'Q':'read examples/flows/bug.blif; strash; &get',
 'F':'read examples/flows/safe.blif; strash',
 'H':'read examples/flows/safe.blif; strash; &get',
 'U':'read examples/lab/shared.blif; strash',
 'B':'read examples/lab/adder8.blif; strash',
 'M':'read_genlib examples/mapping/teaching.genlib; read examples/pilot.blif; strash; map',
 'N':'read_genlib examples/mapping/teaching.genlib; read examples/pilot.blif; strash; &get; &nf',
 'K':'read examples/pilot.blif; strash; &get; &if -K 4',
 'I':'read examples/pilot.blif; strash; if -K 4',
 'D':'read examples/lab/and2.blif; strash',
 'V':'read examples/lab/and2.blif; strash; &get',
 'O':'read examples/lab/and2.blif; strash; &get; &write orig.aig',
 'R':'read examples/lab/and2.blif; strash; write_aiger orig.aig'
}
NAMES=sorted(set(r['name'] for r in records('index')+records('aliases')),key=lambda n:(-len(n),n))
def recipe(v):
    if chr(34) in v and v.startswith('!'):return v[1:]
    parts=[]
    for cmd in v.lstrip('!').split(';'):
        if cmd in MACROS:
            parts.extend(MACROS[cmd].split('; '))
        elif ' ' in cmd or cmd in NAMES:
            parts.append(cmd)
        else:
            name=next((n for n in NAMES if cmd.startswith(n+'_')),None)
            if name is None:raise ValueError(cmd)
            args=cmd[len(name)+1:].replace('_',' ').replace('handbook demo','handbook_demo')
            parts.append(name+' '+args)
    return '\n'.join(parts)
def entries():
    for file in sorted(REF.glob('*.tsv')):
        with file.open(encoding='utf-8-sig') as f:
            for r in csv.DictReader(f,delimiter='\t'):
                if not r.get('recipe'):continue
                if r['recipe']!='-':
                    r['code']=recipe(r['recipe'])
                else:r['code']=''
                yield r
def check(code):
    for st in code.splitlines():
        assert re.fullmatch(r"[a-zA-Z0-9_@&%|. /()+*,=-]+",st) and '..' not in st,st
        name,*args=st.split()
        assert name in NAMES and not any(a.startswith('/') for a in args),st
        assert name not in ('show','show_cut','show_bdd','%show','&show','renamefiles','scandir','load_plugin','sis','capo','mvsis','&solver','&solver2','runsat','runscript','send_aig','send_status','scrgen','sgen'),st
        if name=='source':assert args==['abc.rc']

# A successful exit alone does not establish that a recipe produced its result.
# Keep a separate manifest so losing an artifact in a new capture is visible.
def load_expectations():
    with (REF/'outcomes.csv').open(encoding='utf8') as stream:
        rows=list(csv.DictReader(stream))
    expected={row['command']:row for row in rows}
    if len(expected)!=len(rows) or not rows:raise ValueError('Invalid example manifest')
    return expected

EXPECTED=load_expectations()
def select(names=None):
    tasks={r['name']:r['code'] for r in entries() if r['code'] and not r['recipe'].startswith('!')}
    if tasks.keys()!=EXPECTED.keys():
        raise ValueError('Update the reviewed outcomes for '+str(sorted(tasks.keys()^EXPECTED.keys())))
    requested=set(tasks) if names is None else set(names)
    if not requested:raise ValueError('No examples selected')
    unknown=requested-tasks.keys()
    if unknown:raise ValueError('No replayable example for '+', '.join(sorted(unknown)))
    return {n:v for n,v in tasks.items() if n in requested}

def snapshot(folder):
    return {p.relative_to(folder).as_posix():(p.stat().st_size,hashlib.sha256(p.read_bytes()).digest())
            for p in folder.rglob('*') if p.is_file() and p!=folder/'abc.history'}

def changed_files(folder,before):
    after=snapshot(folder)
    if before.keys()-after.keys():raise ValueError('An input was removed')
    return {name:after[name][0] for name in sorted(after) if after[name]!=before.get(name)}

def observations(text):
    markers=re.findall(r'(?m)^Networks are (?:NOT EQUIVALENT|equivalent)\b|'
                       r'\b(?:UN)?SATISFIABLE\b|^Status\s*=\s*-?\d+|'
                       r'asserted in frame\s+\d+|Property proved|Falsified by UIF \(SAT\)',text)
    return ','.join(' '.join(s.split()) for s in markers)

def verify_result(name,row):
    expected=EXPECTED[name]
    output=row.get('output','')
    query='source abc.rc; '+'; '.join(row['code'].splitlines())
    lines=output.splitlines()
    if 'failed' in row or not lines or ('ABC command line "'+query+'"') not in lines[0]:
        raise ValueError('Missing or mismatched ABC invocation')
    body='\n'.join(s for s in lines[1:] if s.strip() and not s.startswith('Loading resource file'))
    if expected['text']=='yes' and not body:
        raise ValueError('Missing command output')
    if expected['stats']=='yes' and not re.search(r'i/o\s*=',body):
        raise ValueError('Missing circuit statistics')
    if observations(body)!=expected['verdicts']:
        raise ValueError('Unexpected solver result or status')
    files=row['files']
    required=set(expected['files'].split())
    if required!=files.keys():
        raise ValueError('Unexpected or missing file(s): '+', '.join(sorted(required^files.keys())))
    for path,size in files.items():
        if not isinstance(size,int) or size<=0:
            raise ValueError('Empty or invalid file: '+path)
    if name=='&divide':
        for i in (0,1):
            if not re.search(rf'(?m)^Part {i}: .*written to examples/pilot_part{i}\.aig$',body):
                raise ValueError('Missing partition result')
    if name=='&sat3' and re.findall(r'Output\s+(\d+)\s*:\s*SATISFIABLE',body)!=['0','1','2']:
        raise ValueError('Expected three satisfiable cones')

def run(exe,source,cmd,timeout=15,*,name=None):
    check(cmd)
    if name is None:
        matches=[n for n,code in select().items() if code==cmd]
        if len(matches)!=1:raise ValueError('Supply the name of a reviewed recipe')
        name=matches[0]
    with tempfile.TemporaryDirectory() as wd:
        d=Path(wd)
        shutil.copyfile(source/'abc.rc',d/'abc.rc')
        shutil.copytree(ROOT/'examples',d/'examples')
        query='source abc.rc; '+'; '.join(cmd.splitlines())
        before=snapshot(d)
        try:r=subprocess.run([str(exe),'-s','-c',query],cwd=d,capture_output=True,timeout=timeout)
        except subprocess.TimeoutExpired:return {'failed':'timeout'}
        except OSError as exc:return {'failed':'launch: '+type(exc).__name__}
        out=(r.stdout+r.stderr).decode('utf8','replace').replace('\r','')
        out=re.sub(r'\x1b\[[0-9;]*m','',out).strip()
        out='\n'.join(l.rstrip() for l in out.splitlines())

        diagnostic=out
        for message in ('Cex is not defined','cannot be improved','cannot be decomposed using AND-decomposition',
                        'There is no internal fanouts.','File name is not given on the command line. Starting a new record.'):
            diagnostic=diagnostic.replace(message,'')
        trouble=re.search(r'(?im)^\s*(?:usage:|error:|unknown command|unknown option|assertion |aborted|.*has failed|.*failed to |.*cannot |.*can not |.*empty network|.*only works|.*works only|.*should (?:not )?be |.*not available|.*is not |.*not supported|.*requires |.*is missing|.*no current|.*there is no |.*can only recall )',diagnostic)
        if r.returncode or trouble or len(out)>50000 or re.search(r'(?i)(?:[a-z]:\\Users\\|/home/|(?<![\w.])/Users/|[\x00-\x08\x0b\x0c\x0e-\x1f\ufffd])',out):
            return dict(failed='exit '+str(r.returncode) if r.returncode else 'diagnostic or unsafe output')
        try:
            result=dict(code=cmd,output=out,files=changed_files(d,before))
            verify_result(name,result)
            return result
        except ValueError as exc:
            return dict(failed=str(exc),output=out[:1300])
def collect(source,exe,tasks):
    def do(item):
        name,code=item
        result=run(exe,source,code,name=name)
        if 'failed' in result:print(name, result['failed'],result.get('output','').splitlines()[-2:],flush=True)
        return name,result
    with ThreadPoolExecutor(max_workers=3) as p:return dict(p.map(do,tasks.items()))
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('src',type=Path)
    p.add_argument('exe',type=Path)
    p.add_argument('--output',type=Path,required=True)
    p.add_argument('--names',nargs='+')
    a=p.parse_args()
    try:tasks=select(a.names)
    except ValueError as exc:p.error(str(exc))
    if not a.exe.is_file() or not (a.src/'abc.rc').is_file():p.error('Expected ABC executable and abc.rc')
    checks=collect(a.src.resolve(),a.exe.resolve(),tasks)
    write_json(a.output,checks)
    print(len(checks),'runs',sum('failed' in d for d in checks.values()),'flagged for inspection')
    if any('failed' in d for d in checks.values()):raise SystemExit(1)
