"""Reproduce controlled ordinary-network mapping and safety examples, including undecided outcomes."""
import re, argparse, json, hashlib, tempfile, shutil
from pathlib import Path
from catalog import PIN,ROOT,invoke,write_json,table
from experiments import SHA_I10,SHA_RC
from sources import records

flows={'strash':'','balanced':'balance','duplicate':'balance -d','selective':'balance -s',
       'lut3':'if -K 3','lut4':'if -K 4','lut6':'if -K 6','area':'if -K 4 -a',
       'dch4':'dch; print_stats; if -K 4','map':'map','mapArea':'map -a'}
queries=[
 ('sat','AND','read_truth 8; strash; sat','SATISFIABLE'),
 ('sat','XOR','read_truth 6; strash; sat','SATISFIABLE'),
 ('sat','zero','read_truth 0; strash; sat','UNSATISFIABLE'),
 ('sat','different','miter and.blif or.blif; sat','SATISFIABLE'),
 ('sat','identical','miter -i and.blif or.blif; sat','UNSATISFIABLE'),
 ('pdr','safe','read safe.blif; strash; pdr','proved'),
 ('pdr','unsafe','read bug.blif; strash; pdr','frame 2'),
 ('pdr','two','read bug.blif; strash; bmc -F 2','undecided'),
 ('pdr','three','read bug.blif; strash; bmc -F 3','frame 2')]
def collect(src,exe):
    runs=[]
    with tempfile.TemporaryDirectory() as temp:
        d=Path(temp)
        for f in (src/'abc.rc',src/'i10.aig',ROOT/'examples/pilot.blif',ROOT/'examples/mapping/teaching.genlib',
                  *(ROOT/f'examples/lab/{n}.blif' for n in ('adder8','shared','mux16')),
                  *(ROOT/f'examples/flows/{n}.blif' for n in ('and','or','safe','bug'))):
            shutil.copyfile(f,d/f.name)
        assert hashlib.sha256((d/'i10.aig').read_bytes()).hexdigest()==SHA_I10
        assert hashlib.sha256((d/'abc.rc').read_bytes().replace(b'\r\n',b'\n')).hexdigest()==SHA_RC
        def run(design,case,flow,verdict):
            script='source abc.rc; '+flow
            out=re.sub(r'\x1b\[[0-9;]*m','',invoke(exe,d,script)).strip()
            if re.search(r'(?im)^\s*(?:usage:|error:|unknown command|unknown option|assertion |.*has failed)',out):
                raise RuntimeError(out[-800:])
            if verdict=='equivalent':
                assert 'Networks are equivalent' in out and 'NOT EQUIVALENT' not in out,out
                stats=[{k:float(v) if '.' in v else int(v) for k,v in re.findall(r'\b(and|nd|lev|area|delay|choice|edge)\s*=\s*([0-9.]+)',l)}
                       for l in out.splitlines() if 'lev =' in l and 'i/o' in l]
                assert stats and ('and' in stats[-1] or 'nd' in stats[-1]),out
                if case.startswith('map'):assert 'area' in stats[-1] and 'delay' in stats[-1]
            else:
                status={'proved':1,'frame 2':0,'undecided':-1,'SATISFIABLE':0,'UNSATISFIABLE':1}[verdict]
                assert re.search(r'Status\s*=\s*'+str(status)+r'\b',out),out
                if verdict=='proved':assert 'Property proved' in out
                if verdict=='frame 2':assert 'asserted in frame 2' in out
                if design=='sat':assert re.search(r'\b'+verdict+r'\b',out)
                stats=[dict(status=status)]
            runs.append(dict(design=design,case=case,script=script,stats=stats,verdict=verdict,output=out))
        for n in ['pilot','shared','adder8','mux16','i10']:
            file=n+('.aig' if n=='i10' else '.blif')
            for case,body in flows.items():
                s=('read_genlib teaching.genlib; ' if case.startswith('map') else '')+'read '+file+'; strash; '
                run(n,case,s+(body+'; ' if body else '')+'print_stats; cec '+file,'equivalent')
        for n,k,cmd,verdict in queries:run(n,k,cmd+'; print_status',verdict)
    return dict(abc=PIN,runs=runs)
def flat(data):
    rows=[]
    for r in data['runs']:
        v=r['stats'][-1]
        rows.append(dict(design=r['design'],case=r['case'],verdict=r['verdict'],**{k:v.get(k,'') for k in ['and','nd','lev','edge','area','delay','status']}))
    return rows
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('source',type=Path)
    p.add_argument('exe',type=Path)
    p.add_argument('--out',type=Path,default=ROOT/'data/evidence')
    a=p.parse_args()
    data=collect(a.source.resolve(),a.exe.resolve())
    write_json(a.out/'tutorials.json',data)
    table(a.out/'tutorials.csv',flat(data))
    print(len(data['runs']),'tutorial cases passed')
