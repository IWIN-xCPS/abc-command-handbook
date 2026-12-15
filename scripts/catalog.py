"""Rebuild the pinned ABC inventory in a clean directory. Python 3.10+, stdlib only."""
import argparse, csv, hashlib, json, re, shutil, subprocess, tempfile
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PIN = '564d3abc8d9b6d68d37e4a588318a4a951d14708'
OLD = '8710c4cbdc94d0f309f8ee3fa4f0933a8da3d589'
PILOT = 'read strash balance rewrite refactor resub dch &dch if &if cec resyn2'.split()
# Confirmed in the same translation unit. Same C spelling in different
# translation units (e.g. &glucose and &glucose2) is not evidence of identity.
SHORT = dict(zip('b clp hi pf pfan pg ps psu st &r &w &write_truths read_library write_library print_library'.split(),
                 'balance collapse history print_factor print_fanio print_gates print_stats print_supp strash &read &write &write_truth read_genlib write_genlib print_genlib'.split()))
EQUAL = {'r2rs':'resyn2rs','c2rs':'compress2rs','fix_blif':'blif2aig'}
PREFIX = {'&':'gia-', '%':'word-', '|':'pla-', '@':'sn-'}
def slug(name):
    return PREFIX.get(name[0],'')+name.lstrip('&%|@')

def write_json(p,obj):
    p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')

def table(p,rows,fields=None):
    p.parent.mkdir(parents=True,exist_ok=True)
    with p.open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=fields or list(rows[0]),lineterminator='\n')
        w.writeheader()
        w.writerows(rows)

def source_index(src):
    reg=defaultdict(list)
    dyn=[]
    # Pinned upstream uses four extensions and a single-line call at each site.
    token=r'(?s)/\*.*?\*/|//[^\n]*|"(?:\\.|[^"\\])*"|' + r"'(?:\\.|[^'\\])*'"
    def clean(m):
        return '\n'*m[0].count('\n') if m[0].startswith('/') else m[0]
    for p in sorted((src/'src').rglob('*'),key=lambda p:p.as_posix()):
        if p.suffix not in ('.c','.cc','.cpp','.h'):continue
        b=p.read_bytes()
        if b'Cmd_CommandAdd' not in b:continue
        s=re.sub(token,clean,b.decode('utf8','replace'))
        rel=p.relative_to(src).as_posix()
        stack=[]
        for i,l in enumerate(s.splitlines(),1):
            if re.match(r'\s*#\s*if',l):stack.append(l.strip())
            elif re.match(r'\s*#\s*else',l) and stack:stack[-1]='else '+stack[-1]
            elif re.match(r'\s*#\s*elif',l) and stack:stack[-1]=l.strip()
            elif re.match(r'\s*#\s*endif',l) and stack:stack.pop()
            for call in re.finditer(r'\bCmd_CommandAdd\s*\(\s*\w+\s*,([^;]+)\)\s*;',l):
                m=re.fullmatch(r'\s*"([^"]+)"\s*,\s*"([^"]+)"\s*,\s*(\w+)\s*,\s*(\d+)\s*',call[1])
                o={'source':rel,'line':i,'guard':' / '.join(stack)}
                if not m:
                    dyn.append(dict(o,expression=call[1].strip()))
                    continue
                g,n,f,c=m.groups()
                reg[n].append(dict(o,group=g,handler=f,change_flag=int(c)))
    return reg,dyn

def invoke(exe,wd,script):
    r=subprocess.run([str(exe),'-s','-c',script],cwd=wd,capture_output=True,timeout=60)
    out=(r.stdout+r.stderr).decode('utf8','replace').replace('\r','')
    if r.returncode:raise RuntimeError((script,r.returncode,out))
    return out

def get_groups(out):
    groups={}
    g=''
    for l in out.splitlines():
        if l.endswith(' commands:'):g=l[:-10].strip()
        elif g:
            for n in l.split():
                assert n not in groups,n
                groups[n]=g
    assert len(groups)>100
    return groups

def capture(src,exe,out):
    out.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        shutil.copyfile(src/'abc.rc',Path(tmp)/'abc.rc')
        for k,c in [('help','help'),('help-all','help -a'),('alias','source abc.rc; alias')]:
            s=invoke(exe,tmp,c)
            (out/(k+'.txt')).write_text('\n'.join(l.rstrip() for l in s.splitlines())+'\n',encoding='utf-8',newline='\n')

def collect(src,out):
    data=out/'data'
    evidence=data/'evidence'
    src=src.resolve()
    ver=src/'.gitcommit'
    if ver.exists() and len(ver.read_text().strip())==40:
        assert ver.read_text().strip()==PIN,'Unexpected ABC revision'
    def txt(name):return (evidence/(name+'.txt')).read_text(encoding='utf8')
    allcmd=get_groups(txt('help-all'))
    visible=get_groups(txt('help'))
    assert visible.items()<=allcmd.items()
    reg,dyn=source_index(src)
    missing=set(allcmd)-set(reg)
    if missing:raise ValueError('Runtime names not bound to a registration: '+str(missing))
    rc={}
    for i,l in enumerate((src/'abc.rc').read_text(encoding='utf8').splitlines(),1):
        if l.startswith('alias '):
            _,n,exp=l.split(maxsplit=2)
            rc[n]=(exp.strip().strip('"'),i)
    actual=dict(l.split(maxsplit=1) for l in txt('alias').splitlines() if l.strip() and not l.startswith(('=', 'Loading ', 'ABC command')))
    normalize=lambda s:' '.join(s.split())
    assert {k:normalize(v[0]) for k,v in rc.items()}=={k:normalize(v) for k,v in actual.items()},'alias output mismatch'
    def choose(n):
        # mainInit.c calls If_Init, not Fpga_Init. scrgen depends on WIN32.
        a=[v for v in reg[n] if v['group']==allcmd[n]]
        if n=='scrgen':a=[v for v in a if v['handler']==('CmdCommandScrGen' if 'scandir' in allcmd else 'CmdCommandScrGenLinux')]
        if n in ('read_lut','print_lut'):a=[v for v in a if v['handler'].startswith('If_')]
        if len(a)!=1:raise ValueError((n,a))
        return a[0]
    for a,b in SHORT.items():
        if a in allcmd:
            x,y=choose(a),choose(b)
            assert (x['source'],x['handler'],x['change_flag'])==(y['source'],y['handler'],y['change_flag']),a
    for a,b in EQUAL.items():assert rc[a][0]==rc[b][0]
    builtin=[]
    for n in sorted(allcmd):
        canonical=SHORT.get(n,n)
        builtin.append(dict(name=n,canonical=canonical,id=slug(canonical),visible=n in visible,**choose(n)))
    aliases=[]
    def unresolved(n,parents=()):
        if n in parents:return {n}
        if n not in rc:return set() if n in allcmd else {n}
        return set().union(*(unresolved(t.split()[0],parents+(n,)) for t in rc[n][0].split(';') if t.strip()))
    for n,(exp,i) in sorted(rc.items()):
        kind='script' if ';' in exp else ('preset' if len(exp.split())>1 else 'alias')
        target=exp.split()[0]
        canon=EQUAL.get(n,n) if kind=='script' else SHORT.get(target,target)
        aliases.append(dict(name=n,kind=kind,canonical=canon,expansion=exp,line=i,also_builtin=n in allcmd,
                            unresolved=' '.join(sorted(unresolved(n)))))
    ids=[slug(r) for r in set(x['canonical'] for x in builtin+aliases if not x.get('unresolved'))]
    assert len(set(ids))==len(ids)
    extras=[dict(name=n,**v) for n in sorted(reg) for v in reg[n] if n not in allcmd or v!=choose(n)]
    catalog=dict(abc_revision=PIN,handbook_revision=OLD,commands=builtin,rc=aliases,other_registrations=extras,dynamic_registrations=dyn)
    write_json(data/'registry.json',catalog)
    table(data/'builtins.csv',builtin)
    table(data/'aliases.csv',aliases)
    table(data/'alternate-sites.csv',extras,['name','source','line','guard','group','handler','change_flag'])
    print('builtins, visible, distinct targets, rc, alternate, dynamic:',len(builtin),len(visible),len(set(x['canonical'] for x in builtin)),len(aliases),len(extras),len(dyn))
    print('rc entries with missing dependencies:',[x['name'] for x in aliases if x['unresolved']])
    return catalog

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('abc_source',type=Path)
    p.add_argument('--exe',type=Path,help='Capture fresh evidence. Without this flag, use archived evidence.')
    p.add_argument('--out',type=Path,default=ROOT)
    a=p.parse_args()
    if a.exe:capture(a.abc_source,a.exe.resolve(),a.out/'data/evidence')
    collect(a.abc_source,a.out)
