"""Build a single self-contained offline HTML file, also suitable for static hosting."""
from pathlib import Path
import base64, hashlib, io, json, re, sys, zipfile
import markdown
from languages import for_reader
from illustrations import assets
from diagrams import library
from tutorial_pages import assets as tutorial_assets
from sources import CORE, ROOT, PIN, records
from options import data

def load(p):
    return (ROOT/p).read_text(encoding='utf8')

def render(md):
    s=markdown.markdown(for_reader(md),extensions=['tables','fenced_code','sane_lists'])
    s=re.sub(r'href="(?:\.\./docs/(?:zh|en)/commands/|\.\./|commands/)?([a-z0-9_-]+)\.md"',r'href="#\1"',s)
    s=s.replace('href="#experiments"','href="#lab"')
    s=re.sub(r'<img alt="([^"]*)" src="\.\./figures/([a-z0-9_-]+)\.svg"\s*/?>',r'<img alt="\1" data-figure="\2.svg">',s)
    return s.replace('<table>','<div class="scroll"><table>').replace('</table>','</table></div>')

RC_DIGEST='bbb7cc9c0c7015baa7e83b92c48f7123a4984fc89360ea95b7f4e2087f37fbde'

def example_files():
    buf=io.BytesIO()
    paths={}
    with zipfile.ZipFile(buf,'w') as arc:
        inputs=[ROOT/'abc.rc',ROOT/'ABC-COPYRIGHT.txt',ROOT/'LICENSE']
        for f in sorted((ROOT/'examples').rglob('*')):
            if not f.is_file() or f.suffix not in {'.blif','.v','.genlib','.profile','.cnf','.json','.pla'}:continue
            if f.is_symlink() or not f.resolve().is_relative_to((ROOT/'examples').resolve()):raise ValueError(f)
            if f.name in paths:raise ValueError('Ambiguous experiment input '+f.name)
            paths[f.name]=f.relative_to(ROOT).as_posix()
            inputs.append(f)
        for f in inputs:
            if f.is_symlink():raise ValueError(f)
            body=f.read_bytes().replace(b'\r\n',b'\n')
            if f.name=='abc.rc' and hashlib.sha256(body).hexdigest()!=RC_DIGEST:
                raise ValueError('Restore the pinned abc.rc before distributing the examples')
            entry=zipfile.ZipInfo(f.relative_to(ROOT).as_posix())
            entry.create_system=3
            entry.external_attr=0o100644<<16
            arc.writestr(entry,body)
    return paths,base64.b64encode(buf.getvalue()).decode('ascii')

def local_script(script,paths):
    # Expand basenames only in the runnable copy. Keep the recorded log verbatim.
    def filename(m):
        n=m[0]
        return n if n=='i10.aig' else paths[n]
    return re.sub(r'(?<![\w/])\w+\.(?:blif|aig|genlib)\b',filename,script).replace('; ','\n')

def catalog():
    d={'docs':{},'pin':PIN,'tests':[], 'items':records('catalog'),'aliases':records('aliases'),
       'previous':records('reference/previous'),
       'unresolved':records('unresolved'),'raw':[r['name'] for r in records('builtins')]}
    for f in ('pilot','core-flows','core-mapping','core-opt'):d['tests']+=data(f+'.json')
    for f in ('lab','tutorials'):d[f]=data('experiments.json' if f=='lab' else 'tutorials.json')
    d['diagrams']=library()
    d['views']=assets(d['lab'])
    d['notices']=load('LICENSE')+'\n\n'+load('ABC-COPYRIGHT.txt')
    d['figures']=tutorial_assets(d['tutorials'])
    paths,d['archive']=example_files()
    for run in d['lab']['runs']+d['tutorials']['runs']:
        run['local']=local_script(run['script'],paths)
    d['csv']=load('data/evidence/measurements.csv')
    d['csv2']=load('data/evidence/tutorials.csv')
    for k,page in [('labGuide','experiments'),('glossary','glossary'),('paths','paths')]:
        d[k]={lng:render(load(f'docs/{lng}/{page}.md')) for lng in ['zh','en']}
    runs=data('reference.json')
    handlers=data('handlers.json')['handlers']
    lookup={r['name']:r['id'] for r in d['items']}
    d['core']=[lookup[n] for n in CORE]
    d['order']=d['core']+[r['id'] for r in d['items'] if r['name'] not in CORE]
    for r in d['items']:
        n,k=r['name'],r['id']
        r.update(other_names=r['alternate_names'],handler=handlers[n]['handler'])
        d['docs'][k]={'name':n}
        for lang in ('zh','en'):
            md=load(f'docs/{lang}/commands/{k}.md')
            d['docs'][k][lang]=render(md)
        if n in runs:
            run=runs[n]
            d['tests'].append(dict(id=k,example=1,code=run['code'],output=run['output'],appended='',verdict=''))
    return d

def template():
    s=load('scripts/view.html')
    for tag,f in [('DIAGRAM-CSS','diagrams.css'),('DIAGRAM-JS','diagrams.js'),('HOME-CSS','home.css'),('HOME-JS','home.js'),('DEPTH-CSS','depth.css'),('DEPTH-JS','depth.js'),('TUTORIAL-CSS','tutorial.css'),('TUTORIAL-JS','tutorial.js')]:
        s=s.replace('/*'+tag+'*/',load('scripts/'+f))
    return s

def build(dest):
    d=catalog()
    s=template().replace('/*CATALOG*/',json.dumps(d,ensure_ascii=False,separators=(',',':')).replace('</','<\\/'))
    dest.parent.mkdir(exist_ok=True,parents=True)
    dest.write_text(s,encoding='utf8',newline='\n')
    print(len(d['docs']),'guides,',len(d['tests']),'recorded examples,',dest.stat().st_size,'bytes')

if __name__=='__main__':
    build(Path(sys.argv[1] if len(sys.argv)>1 else 'site/index.html'))
