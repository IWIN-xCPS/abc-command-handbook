"""Extract source evidence. This is a static index, never execute unknown commands."""
import re, json, sys
from pathlib import Path
from collections import defaultdict
from catalog import ROOT, PILOT, slug, table

def extract(src):
    commands=json.loads((ROOT/'data/registry.json').read_text(encoding='utf8'))['commands']
    handlers={r['handler'] for r in commands}
    functions=defaultdict(list)
    # Keep original line numbers when removing comments.
    namepat=r'(?m)^[ \t]*(?:(?:static|inline|extern)\s+)*int\s+(\w+)\s*\([^;{}]*\)\s*\{'
    for f in sorted((src/'src').rglob('*'),key=lambda x:x.as_posix()):
        if f.suffix not in {'.c','.cpp','.cc'}:continue
        b=f.read_bytes()
        if b'Abc_Frame_t' not in b:continue
        s=b.decode('utf8','replace')
        # In this revision the two branches open the same if block. Reading
        # both would make the brace counter consume the next function.
        if f.name=='abcSat.c':
            s=re.sub(r'(?m)^#if defined\(__wasm\)\n[ \t]*if \(1\) \{\n#else\n(?=[ \t]*if \(system\(pCommand\))','\n\n\n',s)
        s=re.sub(r'(?s)/\*.*?\*/|//[^\n]*|"(?:\\.|[^"\\])*"|' + r"'(?:\\.|[^'\\])*'",lambda m:'\n'*m[0].count('\n') if m[0].startswith('/') else m[0],s)
        for m in re.finditer(namepat,s):
            if m[1] not in handlers:continue
            begin=s.count('\n',0,m.start())+1
            if m[1]=='CmdCommandUndo' and begin==1238:
                assert '#if 0' in '\n'.join(s[:m.start()].splitlines()[-30:])
                continue
            depth=1
            for z in re.finditer(r'''(?:"(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*'|[{}])''',s[m.end():]):
                if z[0]=='{':depth+=1
                if z[0]=='}':depth-=1
                if not depth:
                    body=s[m.end():m.end()+z.start()]
                    break
            else:continue
            # A literal getopt string is just the parser's accepted alphabet.
            opt=re.findall(r'\bExtra_UtilGetopt\s*\(\s*argc\s*,\s*argv\s*,\s*"([^"]*)"\s*\)',body)
            usage=re.search(r'"\s*usage:\s*([^"\\]+)',body,re.I)
            functions[m[1]].append((f.relative_to(src).as_posix(),begin,' '.join(opt),usage[1].strip() if usage else ''))
    rows=[]
    for r in commands:
        sites=functions[r['handler']]
        same=[s for s in sites if s[0]==r['source']]
        resolved=same if same else sites
        file,line,opt,use=resolved[0] if len(resolved)==1 else ('','','','')
        rows.append(dict(name=r['name'],function=r['handler'],definition=file,line=line,getopt_literal=opt,usage_fragment=use))
        if r['name'] in PILOT:
            print(r['name'],file,line,opt)
            assert file and opt,r
    print('handlers',sum(bool(r['definition']) for r in rows),'parsers',sum(bool(r['getopt_literal']) for r in rows))
    print('not resolved',[r['name'] for r in rows if not r['definition']][:40])
    assert all(r['definition'] for r in rows)
    table(ROOT/'data/interfaces.csv',rows)
if __name__=='__main__':extract(Path(sys.argv[1]))
