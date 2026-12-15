"""Exercise the handbook example and option semantics with a trusted local ABC executable."""
from pathlib import Path
import argparse
import re
import shutil
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
PILOT = 'read examples/pilot.blif'
GIA = PILOT + '; strash; &get; '

def check(exe):
    def invoke(query, *, files=(), interactive=False, help_text=False):
        with tempfile.TemporaryDirectory() as folder:
            wd=Path(folder)
            shutil.copytree(ROOT/'examples',wd/'examples')
            args=[exe,'-s']
            if not interactive:
                args.extend(['-c',query])
            proc=subprocess.run(args,input=(query+'\nquit\n').encode() if interactive else b'',
                                cwd=wd,capture_output=True,check=True,timeout=20)
            text=(proc.stdout+proc.stderr).decode('utf8').replace('\r','')
            text=re.sub(r'\x1b\[[0-9;]*m','',text)
            if not help_text and re.search(r'(?im)^\s*(usage:|error:|.*unknown option|.*has failed)',text):
                raise ValueError(text[-500:])
            output=[(wd/name).read_bytes() for name in files]
            assert all(output),files
            return '\n'.join(l for l in text.splitlines() if 'ABC command line "' not in l),output

    snippet=(ROOT/'reports/reproduction.md').read_text(encoding='utf8').split('\x60\x60\x60abc\n',1)[1].split('\n\x60\x60\x60')[0]
    assert snippet.splitlines()==[PILOT,'strash','print_stats','balance','print_stats','cec examples/pilot.blif']
    log,_=invoke(snippet,interactive=True)
    assert re.findall(r'and\s*=\s*(\d+)\s+lev\s*=\s*(\d+)',log)==[('20','7'),('20','4')]
    assert 'Networks are equivalent' in log and 'NOT EQUIVALENT' not in log
    _,tables=invoke(GIA+'&write_truth a.txt; &write_truth -r b.txt; &write_truth -x c.txt',
                    files=['a.txt','b.txt','c.txt'])
    plain,reverse,binary=[x.decode('ascii').splitlines() for x in tables]
    assert len(plain)==len(binary)==3 and plain==reverse and plain!=binary
    assert all(int(x,16)==int(y,2) for x,y in zip(plain,binary))
    assert any(bits!=bits[::-1] for bits in binary)
    for flags in ['',' -i',' -s',' -s -C 1 -v -i']:
        log,_=invoke(GIA+'&sat3'+flags)
        rows=re.findall(r'Output\s+(\d+)\s*:\s*SATISFIABLE',log)
        if '-s' in flags:
            assert rows==['0','1','2'] and 'UNSATISFIABLE' not in log
        else:
            assert not rows and 'Total: SATISFIABLE' in log
    parts=['examples/pilot_part0.aig','examples/pilot_part1.aig']
    x,y=[invoke(GIA+'&divide -P 2'+flags,files=parts) for flags in ('',' -v')]
    assert x[0]==y[0] and 'Part 1:' in x[0]
    assert all(p.startswith(b'aig ') for p in x[1]+y[1])
    for flags in ('',' -r'):
        log,_=invoke(PILOT+'; bdd'+flags+'; print_stats')
        assert re.search(r'\bbdd\s*=\s*29\b',log)
    for flags,expected in [('-d -d','d'),('-d -n','n'),('-n -d','d')]:
        log,_=invoke('sop '+flags+' -h',help_text=True)
        assert re.findall(r'-([dn])\s+.*?\[default = yes\]',log)==[expected]
    print('Handbook example and option controls passed for &write_truth, &sat3, &divide, bdd and sop.')

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('abc',type=Path)
    check(parser.parse_args().abc.resolve())
