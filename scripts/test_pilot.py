"""Re-run the two examples on each pilot page using the pinned abc.rc in a temporary directory."""
import csv, re, shutil, tempfile, argparse
from pathlib import Path
from catalog import ROOT, PIN, PILOT, slug, invoke, write_json

FENCE = re.compile(r'\x60\x60\x60abc\n(.*?)\n\x60\x60\x60', re.S)
LINK = re.compile(r'\]\(([^ )]+)\)')
SRC = 'https://github.com/berkeley-abc/abc/blob/'+PIN+'/'
OK='Networks are equivalent'
NEG='Networks are NOT EQUIVALENT'
EXPECTED={'balance':[('and',20,4),('and',21,None)],'if':[('nd',7,3),('nd',5,2)],
          'dch':[('nd',7,2),('nd',7,3)],'gia-if':[('lut',7,3),('lut',7,2)],
          'gia-dch':[('lut',7,2),None],'resyn2':[('and',19,4),('and',19,4)],
          'resub':[('and',20,None),('and',21,None)],'refactor':[None,('and',19,None)],
          'strash':[('and',20,7),None],'read':[('nd',14,None),('and',20,7)]}
def examples(abc):
    with (ROOT/'data/interfaces.csv').open(encoding='utf-8-sig') as f:
        alphabets={r['name']:set(r['getopt_literal']) for r in csv.DictReader(f)}
    total=0
    for cmd in PILOT:
        key=slug(cmd)
        blocks=[]; links=[]
        for lang in ('zh','en'):
            page=ROOT/f'docs/{lang}/commands/{key}.md'
            md=page.read_text(encoding='utf8')
            assert md.startswith('# '+chr(96)+cmd+chr(96)+'\n'),page
            assert len(re.findall(r'^## ',md,re.M))==6,page
            options=re.findall(r'^\|\s*\x60-([A-Za-z])',md,re.M)
            if cmd!='resyn2':
                assert set(options)==alphabets[cmd] and len(set(options))==len(options),(page,set(options)^alphabets[cmd])
                if lang=='zh':total+=len(options)
            code=FENCE.findall(md)
            assert len(code)==2,page
            blocks.append(code)
            anchors=set()
            for link in LINK.findall(md):
                if link.startswith(SRC):
                    file,selection=link[len(SRC):].split('#L')
                    lines=[int(i) for i in selection.split('-L')]
                    assert 1<=min(lines)<=max(lines)<=len((abc/file).read_bytes().splitlines()),(page,link)
                    anchors.add(link)
                elif link.startswith('https://github.com/berkeley-abc/abc/blob/'):
                    raise ValueError(link)
                elif '://' not in link:
                    assert (page.parent/link.split('#')[0]).is_file(),(page,link)
            assert len(anchors)>=2,page
            links.append(anchors)
        assert links[0]==links[1],(key,links[0]^links[1])
        assert blocks[0]==blocks[1],key
        for i,code in enumerate(blocks[0]):
            yield key,i,code
    print('Checked option rows per language:',total)
def run(src,exe):
    records=[]
    for key,i,code in examples(src):
        cmds=[x.strip() for x in code.splitlines() if x.strip()]
        # Only the reviewed pilot vocabulary is allowed. No shell interpolation.
        for line in cmds:
            assert line.split()[0] in set(PILOT)|{'alias','print_stats','&ps','&get'},line
            assert re.fullmatch(r'[A-Za-z0-9./ &_-]+',line) and '..' not in line,line
        test='; '.join(cmds)
        expected=NEG if (key,i)==('cec',1) else OK
        extra=''
        if not cmds[-1].startswith('cec '):
            if '&get' in cmds:
                # The fixture has identical PI/PO order after &put. Its port names may change.
                extra='; &put; cec -n examples/pilot.blif'
            elif not 'strash' in cmds:
                extra='; strash; cec examples/pilot.blif'
            else:
                extra='; cec examples/pilot.blif'
        with tempfile.TemporaryDirectory() as wd:
            shutil.copyfile(src/'abc.rc',Path(wd)/'abc.rc')
            (Path(wd)/'examples').mkdir()
            shutil.copyfile(ROOT/'examples/pilot.blif',Path(wd)/'examples/pilot.blif')
            out=invoke(exe,wd,'source abc.rc; '+test+extra)
        out=re.sub(r'\x1b\[[0-9;]*m','',out)
        if expected not in out or re.search(r'(?im)^\s*(?:usage:|error:|unknown command|unknown option|.*has failed\.)',out):
            raise RuntimeError((key,i,out))
        stats=[l.strip() for l in out.splitlines() if 'lev =' in l or 'lev  =' in l]
        spec=EXPECTED.get(key,[None,None])[i]
        if spec:
            name,num,lev=spec
            assert stats and re.search(r'\b'+name+r'\s*=\s*'+str(num)+r'\b',stats[-1]),(key,stats)
            if lev is not None:assert re.search(r'\blev\s*=\s*'+str(lev)+r'\b',stats[-1]),(key,stats)
        print(key,i+1,expected,stats[-1][:95] if stats else '')
        records.append(dict(id=key,example=i+1,code=code,appended=extra.lstrip('; '),verdict=expected,stats=stats,output=out.strip()))
    assert len(records)==24
    return records
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('source',type=Path)
    p.add_argument('exe',type=Path)
    p.add_argument('--save',type=Path)
    a=p.parse_args()
    records=run(a.source.resolve(),a.exe.resolve())
    if a.save:write_json(a.save,records)
    print('24 pages, 24 distinct example slots with matching translations, 23 positive and one intentional negative check.')
