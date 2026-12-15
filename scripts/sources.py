"""Extract command handler evidence from the pinned ABC source without running a command."""
import csv, re, json, hashlib, argparse
from pathlib import Path
from collections import Counter
from catalog import ROOT, PIN, write_json

def records(filename):
    with (ROOT/'data'/(filename+'.csv')).open(encoding='utf-8-sig') as f:
        return list(csv.DictReader(f))

core = {
    'synthesis':'strash balance rewrite refactor resub dc2 drw drf ifraig sweep cleanup fraig resyn resyn2 compress2 resyn2rs'.split(),
    'formats':'read read_blif write_blif read_aiger write_aiger read_verilog write_verilog write_cnf print_stats print_io print_level'.split(),
    'mapping':'&get &put &ps &read &write &b &dc2 &nf map unmap read_genlib dch &dch if &if'.split(),
    'proof':'cec miter sat prove pdr bmc dsec &cec'.split()
}
CORE=[n for group in core.values() for n in group]
assert len(set(CORE))==len(CORE)==50
ADVANCED='rewrite &if &dch resyn2 cec balance if dch map pdr sat'.split()
QUICK=set('Basic Printing'.split())
def tier(r):
    if r['name'] in ADVANCED:return 'A'
    if r['name'] in CORE:return 'B'
    if r['group'] in QUICK or r['name'].startswith(('print_', 'test','&test','inv_','rec_ps','bms_')):return 'C'
    if r['name'].endswith(('_free','_ps','_print','_dump','_test','_status')):return 'C'
    return 'B'
def batch(r):
    if r['name'] in CORE:return 0
    if r['group'] in ('Basic','Printing','I/O'):return 1
    if r['group'] in ('Synthesis','New AIG','Scripts','Fraiging','DSD manager','Choicing'):return 2
    if r['group'].endswith('mapping') or r['group']=='Physical synthesis':return 3
    if r['group'] in ('Verification','Abstraction','Liveness','Exact synthesis'):return 4
    if r['group']=='Sequential':return 5
    return 6

TOKEN=r'(?s)/\*.*?\*/|//[^\n]*|"(?:\\.|[^"\\])*"|' + r"'(?:\\.|[^'\\])*'"
def strip_comments(s):
    return re.sub(TOKEN,lambda m:'\n'*m[0].count('\n') if m[0].startswith('/') else m[0],s)
def handler(lines,func,line):
    body='\n'.join(lines[line-1:])
    start=body.index('{')
    assert func in body[:start],(line,func)
    b=1
    for match in re.finditer(TOKEN+r'|[{}]',body[start+1:]):
        if match[0]=='{':b+=1
        if match[0]=='}':b-=1
        if not b:
            return body[:start+1+match.end()]
    raise ValueError(func)
def parse(src,cache,r):
    file=r['definition']
    if file not in cache:
        raw=(src/file).read_bytes().replace(b'\r\n',b'\n')
        text=raw.decode('utf8','replace')
        if file.endswith('abcSat.c'):
            text=re.sub(r'(?m)^#if defined\(__wasm\)\n[ \t]*if \(1\) \{\n#else\n(?=[ \t]*if \(system\(pCommand\))','\n\n\n',text)
        cache[file]=(strip_comments(text).splitlines(),hashlib.sha256(raw).hexdigest())
    lines,digest=cache[file]
    begin=int(r['line'])
    body=handler(lines,r['function'],begin)
    end=begin+body.count('\n')
    def at(m):return begin+body.count('\n',0,m.start())
    opts=list(dict.fromkeys(c for c in r['getopt_literal'] if c.isalnum()))
    cases={}
    for m in re.finditer(r"\bcase\s*'([a-zA-Z0-9?])'\s*:",body):
        snippet=body[m.end():].split('break;')[0].split('case \'')[0].strip()
        snippet=' '.join(snippet.split())
        cases.setdefault(m[1],dict(line=at(m),help=bool(re.match(r'goto\s+usage\s*;',snippet)),
                           value=bool(re.search(r'globalUtilOptind|atoi\s*\(|atof\s*\(|Extra_UtilOptarg',snippet)),
                           toggle=bool(re.search(r'\^=\s*1\b',snippet))))
    label=re.search(r'(?m)^\s*usage\s*:',body)
    help_at=at(label) if label else None
    calls={}
    for m in re.finditer(r'\b([A-Z]\w*_\w+)\s*\(',body.split('usage:')[0]):
        call=m[1]
        if call==r['function'] or call.startswith(('ABC_','Abc_Frame','Abc_Print','Extra_Util','Io_ReadFileType','Abc_NtkHas','Abc_NtkIs','Abc_NtkRead','Abc_NtkCheck','Vec_','Gia_ManObjNum','Abc_Clock','Abc_Util','Abc_NtkNodeNum','Abc_NtkLatchNum','Abc_NtkPiNum','Abc_NtkPoNum','Abc_NtkCiNum','Abc_NtkCoNum','Abc_NtkName','Abc_NtkDelete','Abc_NtkForEach')):continue
        if call in ('Gia_ManStop','Gia_ManRegNum','Abc_Alloc','Abc_Free','Gia_ManPiNum','Gia_ManPoNum'):continue
        calls.setdefault(call,at(m))
    literals=[]
    if label:
        for m in re.finditer(r'"((?:\\.|[^"\\])*)"',body[label.start():]):
            text=m[1].replace('\\n',' ').replace('\\t',' ').strip()
            if text:literals.append(text)
    return dict(path=file,handler=r['function'],start=begin,end=end,options=opts,cases=cases,usage=help_at,calls=calls),body,literals
def extract(src,include_text=False):
    api={r['name']:r for r in records('interfaces')}
    cache={};out={};raw={}
    for r in records('index'):
        n=r['name']
        if n in api:
            d,body,lits=parse(src,cache,api[n])
            if include_text:raw[n]=(body,lits)
        else:
            d=dict(path='abc.rc',handler='',start=int(r['line']),end=int(r['line']),options=[],cases={},usage=None,calls={})
        out[n]=d
    return dict(abc=PIN,sha256={p:t[1] for p,t in sorted(cache.items())},handlers=out),raw

if __name__=='__main__':
    a=argparse.ArgumentParser(description=__doc__)
    a.add_argument('abc',type=Path)
    a.add_argument('--verify',action='store_true')
    args=a.parse_args()
    s,_=extract(args.abc)
    dest=ROOT/'data/evidence/handlers.json'
    if args.verify:
        assert json.loads(dest.read_text(encoding='utf8'))==s,'Handler snapshot differs'
    else:write_json(dest,s)
    print(len(s['handlers']),'entries,',len(s['sha256']),'handler source files')
