"""Rebuild the five deep-dive datasets with the pinned ABC. No external Python dependencies."""
from pathlib import Path
import re, hashlib, shutil, sys, tempfile, argparse
from catalog import ROOT, PIN, invoke, table, write_json

LAB=ROOT/'examples'/'lab'
STEPS=['balance','rewrite','refactor','balance','rewrite','rewrite -z','balance','refactor -z','rewrite -z','balance']
DESIGNS=['pilot','shared','adder8','mux16','i10']
SHA_I10='b551b0932703d7d3c5e3b3cd0fc742b484d0f5d8332b1bf3dd7567679d1559d7'
SHA_RC='bbb7cc9c0c7015baa7e83b92c48f7123a4984fc89360ea95b7f4e2087f37fbde'

def fixtures():
    """Create the same small circuits on any OS. Every file is a standalone BLIF."""
    out={'shared':'.model shared\n.inputs a b c d\n.outputs y ac bd\n.names a b ab\n11 1\n.names c d cd\n11 1\n.names ab cd y\n11 1\n.names a c ac\n11 1\n.names b d bd\n11 1\n.end\n'}
    bits=range(8)
    ins=' '.join(f'a{i} b{i}' for i in bits)
    outs=' '.join(f's{i}' for i in bits)
    lines=['.model adder8','.inputs c0 '+ins,'.outputs '+outs+' c8']
    for i in bits:
        lines.extend([f'.names a{i} b{i} p{i}','01 1','10 1',f'.names p{i} c{i} s{i}','01 1','10 1',
                      f'.names a{i} b{i} g{i}','11 1',f'.names p{i} c{i} t{i}','11 1',f'.names g{i} t{i} c{i+1}','1- 1','-1 1'])
    out['adder8']='\n'.join(lines+['.end',''])
    nodes=['x'+str(i) for i in range(16)]
    lines=['.model mux16','.inputs s0 s1 s2 s3 '+' '.join(nodes),'.outputs y']
    for layer in range(4):
        children=[]
        for i in range(0,len(nodes),2):
            name=f'm{layer}_{i//2}' if layer!=3 else 'y'
            lines.extend([f'.names s{layer} {nodes[i]} {nodes[i+1]} {name}','01- 1','1-1 1'])
            children.append(name)
        nodes=children
    out['mux16']='\n'.join(lines+['.end',''])
    # All four use the same named interface. The last reverses the declaration order.
    for n,inputs,cover in [('and2','a b','11 1'),('or2','a b','1- 1\n-1 1'),
                           ('left','a b','10 1'),('swapped','b a','10 1')]:
        out[n]=f'.model {n}\n.inputs {inputs}\n.outputs y\n.names a b y\n{cover}\n.end\n'
    return out

def numbers(l):
    return {k:int(v) for k,v in re.findall(r'\b(and|lev|lut|edge|ch)\s*=\s*(\d+)',l)}
def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def run(src,exe,dest):
    if digest(src/'i10.aig')!=SHA_I10:raise ValueError('Expected upstream i10.aig at '+PIN)
    rc=(src/'abc.rc').read_bytes().replace(b'\r\n',b'\n')
    if hashlib.sha256(rc).hexdigest()!=SHA_RC:raise ValueError('Check the upstream abc.rc revision.')
    runs=[]
    inputs={}
    with tempfile.TemporaryDirectory() as tmp:
        wd=Path(tmp)
        (wd/'abc.rc').write_bytes(rc)
        shutil.copyfile(src/'i10.aig',wd/'i10.aig')
        shutil.copyfile(ROOT/'examples/pilot.blif',wd/'pilot.blif')
        for n,b in fixtures().items():
            file=LAB/(n+'.blif')
            if file.read_text(encoding='utf8')!=b:raise ValueError(str(file))
            shutil.copyfile(file,wd/file.name)
        for f in sorted(wd.iterdir()):inputs[f.name]=digest(f)
        def experiment(design,case,commands,answer='equivalent',family='AIG'):
            cmd='source abc.rc; '+commands
            out=invoke(exe,wd,cmd)
            out=re.sub(r'\x1b\[[0-9;]*m','',out)
            verdict=re.findall(r'Networks are (NOT EQUIVALENT|equivalent)\b',out)
            if verdict!=[answer] or re.search(r'(?im)^\s*(usage:|unknown command|error:|.*has failed\.)',out):
                raise RuntimeError((case,cmd,out))
            aig=[numbers(l) for l in out.splitlines() if 'i/o' in l and 'and =' in l]
            mapped=[numbers(l) for l in out.splitlines() if 'Mapping (K=' in l]
            r=dict(design=design,case=case,family=family,script=cmd,stats=aig,mapping=mapped,verdict=answer,output=out.strip())
            runs.append(r)
            return r
        for design in DESIGNS:
            f=design+('.aig' if design=='i10' else '.blif')
            begin=f'read {f}; strash; '
            check='; cec '+f
            for name,body in [('base',''),('balance','balance'),('rw','rewrite -v'),('rwz','rewrite -z -v'),
                 ('rwz_b','rewrite -z; balance'),('resyn','resyn'),('nozero','; print_stats; '.join(STEPS).replace(' -z','')),
                 ('resyn2','resyn2'),('twice','resyn2; resyn2'),
                 ('trace','; print_stats; '.join(STEPS))]:
                command=begin+('print_stats; '+body+'; ' if body else '')+'print_stats'+check
                r=experiment(design,name,command)
                assert len(r['stats'])==(11 if name in ('trace','nozero') else (1 if not body else 2)),(name,r)
            trace=r['stats']
            if trace[-1]!=next(x for x in runs if x['design']==design and x['case']=='resyn2')['stats'][-1]:
                raise ValueError('Expansion disagrees with alias')
            for mode,choices in [('direct',''),('choice','&dch; '),('merge','&dch -e; ')]:
                for k in ([3,4,6] if mode!='merge' else [4]):
                    script=begin+'&get; '+choices+f'&ps; &if -K {k}; &ps; &put; cec -n {f}'
                    r=experiment(design,mode+str(k),script,family='LUT')
                    assert len(r['mapping'])==1 and len(r['stats'])>=1,r
            for name,before,flags in [('area4','',' -a'),('cuts4','',' -C 4'),('resyn4','resyn2; ','')]:
                script=begin+before+f'&get; &ps; &if -K 4{flags}; &ps; &put; cec -n {f}'
                r=experiment(design,name,script,family='LUT')
                assert len(r['mapping'])==1 and len(r['stats'])>=1,r
            print(design,len(runs),'checks complete',flush=True)
        for n,a,b,flags,ans in [
            ('same','and2','and2','','equivalent'),('logic','and2','or2','','NOT EQUIVALENT'),
            ('sat','and2','or2','-s ','NOT EQUIVALENT'),('names','left','swapped','','equivalent'),
            ('order','left','swapped','-n ','NOT EQUIVALENT')]:
            experiment('gates',n,'cec '+flags+a+'.blif '+b+'.blif',ans,'CEC')
    assert len(runs)==105
    data=dict(abc=PIN,steps=STEPS,designs=DESIGNS,sha256=inputs,runs=runs)
    write_json(dest/'experiments.json',data)
    flat=[]
    for r in runs:
        trace=r['case'] in ('trace','nozero')
        stages=['strash']+[s.replace(' -z','') if r['case']=='nozero' else s for s in STEPS]
        summary=r['stats'][0] if r['family']=='LUT' else (r['stats'] or [{}])[-1]
        for i,v in enumerate(r['stats'] if trace else [summary]):
            m=(r['mapping'] or [{}])[-1]
            flat.append(dict(design=r['design'],family=r['family'],case=r['case'],step=i if trace else '',
                stage=stages[i] if trace else '',and_count=v.get('and',''),aig_depth=v.get('lev',''),
                choices=v.get('ch',''),luts=m.get('lut',''),lut_depth=m.get('lev',''),verdict=r['verdict']))
    table(dest/'measurements.csv',flat)
    return data
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('source',type=Path)
    p.add_argument('exe',type=Path)
    p.add_argument('--out',type=Path,default=ROOT/'data/evidence')
    args=p.parse_args()
    run(args.source.resolve(),args.exe.resolve(),args.out)
