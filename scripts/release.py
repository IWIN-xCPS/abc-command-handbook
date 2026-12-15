"""Build a deterministic release from the curated files only. Never archive Git metadata."""
from pathlib import Path
import hashlib, re, sys, tempfile, zipfile
from sources import ROOT
from preview import build

TOP=('README.zh-CN.md','CONTRIBUTING.zh-CN.md',
     'docs/assets/reader-en.png','docs/assets/reader-zh.png',
     'reports/coverage.zh-CN.md','reports/reproduction.zh-CN.md','reports/inventory.md',
     'reports/coverage.md','reports/inventory.zh.md','reports/reproduction.md',
     'README.md','CONTRIBUTING.md','LICENSE','ABC-COPYRIGHT.txt','abc.rc','requirements.txt',
     '.gitattributes','.gitignore','.github/workflows/handbook.yml','.github/workflows/pages.yml')
RULES=(
    r'(?i)(?:\b[A-Z]:[\\/]+(?:Users|Documents and Settings)[\\/]+[^\\/ \n"{]+|(?<![\w.])/(?:home|Users)/[\w.-]+/)',
    r'(?i)(?:https?://(?:localhost|127[.]0[.]0[.]1)(?:[:/]|$)|[\w.+-]+@[\w-]+(?:\.[a-z0-9-]+)+\b)',
    r'(?:gh[pousr]_[A-Za-z0-9]{25,}|github_pat_[\w]{35,}|[A]KIA[0-9A-Z]{16}|---+BEGIN (?:RSA |OPENSSH |EC )?PRIVATE KEY---+)',
    r'(?i)\b(?:FIXM[E]|TOD[O])\b',
)
def files():
    include=set(TOP)
    for folder,exts in (
        ('data',{'.json','.csv','.txt','.tsv'}),('docs/zh',{'.md','.svg'}),
        ('docs/en',{'.md','.svg'}),
        ('scripts',{'.html','.css','.js','.py'}),('examples',{'.blif','.v','.genlib','.profile','.cnf','.json','.pla'})):
        for p in (ROOT/folder).rglob('*'):
            if not p.is_file() or p.suffix not in exts or p.name=='check_template.py':continue
            if any(c.startswith('.') or c=='__pycache__' for c in p.relative_to(ROOT).parts):continue
            include.add(p.relative_to(ROOT).as_posix())
    return sorted(include)

def scan(name,s):
    for i,pat in enumerate(RULES):
        if re.search(pat,s):raise ValueError(f'Potential private data or editorial marker in {name} (rule {i+1})')
    if '\ufffd' in s or '\x00' in s:raise ValueError(f'Check encoding in {name}')

def content():
    for name in files():
        path=ROOT/name
        assert path.resolve().is_relative_to(ROOT.resolve()) and not path.is_symlink(),name
        value=path.read_bytes()
        if name.endswith('.png'):
            # Browser captures contain only image data. Reject metadata and trailing bytes.
            if not value.startswith(b'\x89PNG\r\n\x1a\n'):
                raise ValueError(f'Invalid screenshot in {name}')
            pos=8
            while pos<len(value):
                kind=value[pos+4:pos+8]
                if kind not in (b'IHDR',b'IDAT',b'IEND'):
                    raise ValueError(f'Unexpected PNG chunk in {name}')
                pos+=int.from_bytes(value[pos:pos+4],'big')+12
                if kind==b'IEND':break
            if pos!=len(value) or value[-8:-4]!=b'IEND':
                raise ValueError(f'Incomplete screenshot in {name}')
        else:
            value=value.replace(b'\r\n',b'\n')
            scan(name,value.decode('utf8'))
        yield name,value

def pack(dest):
    dest.parent.mkdir(exist_ok=True,parents=True)
    with tempfile.TemporaryDirectory() as tmp:
        target=Path(tmp)/'ABC-Handbook.html'
        build(target)
        items=dict(content())
        scan(target.name,target.read_text(encoding='utf8'))
        items[target.name]=target.read_bytes()
        assert '.git' not in items and len([k for k in items if '/commands/' in k])==1654
        with zipfile.ZipFile(dest,'w') as archive:
            for name,value in sorted(items.items()):
                member=zipfile.ZipInfo('ABC-Handbook/'+name,(2026,12,15,0,0,0))
                member.create_system=3
                member.external_attr=0o100644 << 16
                archive.writestr(member,value,compress_type=zipfile.ZIP_DEFLATED,compresslevel=7)
        with zipfile.ZipFile(dest) as archive:
            assert archive.testzip() is None
            for k,v in items.items():assert archive.read('ABC-Handbook/'+k)==v
    print(len(items),'files including HTML. SHA-256',hashlib.sha256(dest.read_bytes()).hexdigest())

if __name__=='__main__':
    pack(Path(sys.argv[1] if len(sys.argv)>1 else 'dist/ABC-Handbook.zip'))
