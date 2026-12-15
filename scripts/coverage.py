"""Map legacy pages to canonical entries, and render an index without duplicate articles."""
import argparse, collections, csv, hashlib, json, re
from pathlib import Path
from catalog import ROOT, PIN, OLD, slug, table, write_json

def read_old(old):
    pages=[]
    for p in sorted((old/'commands').glob('*/*.md'),key=lambda p:p.as_posix()):
        src=p.read_bytes()
        md=src.decode('utf-8-sig')
        name=re.search(r'命令名称[^\n]*?[\x60]([^\x60\n]+)[\x60]',md)
        if not name:
            name=re.search(r'命令名称[^\n]*?[：:]\s*\*{0,2}\s*([|%&@]?[a-zA-Z0-9_]+)',md)
        title=md.splitlines()[0].strip('# ').replace('ABC命令研究：','').strip(' '+chr(96))
        n=name[1].strip() if name else ''
        assert re.fullmatch(r'[|%&@]?[a-zA-Z0-9_]+',n),(p,n)
        path=p.relative_to(old).as_posix()
        pages.append(dict(path=path,declared=n,title=title,stale_abc_c='src/base/abci/abc.c' in md,
                          blob_sha=hashlib.sha1(b'blob '+str(len(src)).encode()+b'\0'+src).hexdigest()))
    assert len(pages)==591,('Expected an unmodified checkout of '+OLD,len(pages))
    return pages

def main(src,out):
    data=out/'data'
    docs=out/'docs' if (out/'docs').is_dir() else ROOT/'docs'
    raw=data/'legacy-inventory.json'
    if src:
        pages=read_old(src)
        write_json(raw,pages)
    else:pages=json.loads(raw.read_text(encoding='utf8'))
    reg=json.loads((data/'registry.json').read_text(encoding='utf8'))
    entries={}; matches=collections.defaultdict(list); stems=collections.defaultdict(list)
    names={}
    for r in reg['commands']:
        x=r['canonical']; names[r['name']]=x
        if x==r['name']:
            entries[x]=dict(name=x,id=slug(x),kind='builtin',group=r['group'],source=r['source'],
                        line=r['line'],handler=r['handler'],guard=r['guard'])
    for r in reg['rc']:
        if r['unresolved']:continue
        x=r['canonical']
        if r['name'] in names:assert names[r['name']]==x
        names[r['name']]=x
        if r['kind']=='script' and x==r['name']:
            entries[x]=dict(name=x,id=slug(x),kind='script',group='Scripts',source='abc.rc',line=r['line'],handler='',guard='')
    assert set(names.values())==set(entries)
    for p in pages:
        x=names.get(p['declared'],'')
        p['canonical']=x
        p['title_conflict']=p['declared']!=p['title']
        p['in_catalog']=bool(x)
        stems[Path(p['path']).stem].append(p)
        if x:matches[x].append(p)
    rows=[]; dup=[]
    for n,v in sorted(entries.items()):
        paths=matches[n]
        # Prefer the spelled-out page in a same-identity group. Ranking selects
        # an audit reference only, never the factual content of the new page.
        paths.sort(key=lambda p:(p['declared']!=n,p['title_conflict'],p['stale_abc_c'],p['path']))
        v['other_names']=' '.join(sorted(k for k,t in names.items() if t==n and k!=n))
        v['legacy_count']=len(paths)
        v['legacy_primary']=paths[0]['path'] if paths else ''
        absent=[lang for lang in ('zh','en') if not (docs/lang/'commands'/(v['id']+'.md')).is_file()]
        v['status']='missing' if absent else 'bilingual'
        v['missing_languages']=' '.join(absent)
        for j,p in enumerate(paths):
            p['route']='primary' if j==0 else 'merge'
            p['primary']=v['legacy_primary']
        if len(paths)>1:
            dup.append(dict(canonical=n,primary=v['legacy_primary'],others=' '.join(p['path'] for p in paths[1:]),
                            basis='same-name' if len({p['declared'] for p in paths})==1 else 'same-handler-or-alias'))
        rows.append(v)
    for p in pages:
        if not p['canonical']:
            p['route']='hold';p['primary']=''
    assert len(rows)==len({r['id'].lower() for r in rows})
    assert sum(r['legacy_count'] for r in rows)+sum(not p['in_catalog'] for p in pages)==len(pages)
    cross=[]
    for stem,g in sorted(stems.items()):
        if len(g)<2:continue
        identities={p['canonical'] or '?'+p['declared'] for p in g}
        cross.append(dict(stem=stem,count=len(g),targets=' '.join(sorted(identities)),paths=' '.join(p['path'] for p in g),
                         review='hold' if any(not p['in_catalog'] for p in g) else ('separate' if len(identities)==len(g) else ('merge' if len(identities)==1 else 'split+merge'))))
    for file,recs in [('index',rows),('missing',[r for r in rows if r['status']=='missing']),('old-gaps',[r for r in rows if not r['legacy_count']]),
                     ('duplicates',dup),('filename-collisions',cross),('migration',pages),('unresolved',[p for p in pages if not p['in_catalog']])]:
        table(data/(file+'.csv'),recs,list(rows[0]) if file=='missing' else None)
    groups=[]
    for g in sorted({x['group'] for x in rows}):
        a=[x for x in rows if x['group']==g]
        groups.append(dict(group=g,canonical=len(a),legacy=sum(bool(i['legacy_count']) for i in a),bilingual=sum(i['status']=='bilingual' for i in a),
                           without_page=sum(i['status']=='missing' for i in a)))
    table(data/'coverage.csv',groups)
    summary=dict(baseline=PIN,old=OLD,files=len(pages),distinct_filenames=len(stems),distinct_declared=len({p['declared'] for p in pages}),
            collision_groups=len(cross),collision_files=sum(r['count'] for r in cross),collision_kind=dict(collections.Counter(x['review'] for x in cross)),
            stale_abc_c=sum(x['stale_abc_c'] for x in pages),title_conflict=sum(p['title_conflict'] for p in pages),
            unknown=len([p for p in pages if not p['canonical']]),registered=len(reg['commands']),rc=len(reg['rc']),
            canonical=len(entries),kinds=dict(collections.Counter(r['kind'] for r in rows)),legacy_targets=sum(bool(r['legacy_count']) for r in rows),
            duplicates=len(dup),redundant=sum(max(0,r['legacy_count']-1) for r in rows),old_gaps=sum(not r['legacy_count'] for r in rows),
            filled=sum(not r['legacy_count'] and r['status']=='bilingual' for r in rows),
            status={k:sum(r['status']==k for r in rows) for k in ('bilingual','missing')})
    write_json(data/'summary.json',summary)
    print(json.dumps(summary,ensure_ascii=False,indent=2))
    for p in pages:
        if not p['canonical']:print('hold',p['path'],p['declared'])

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--legacy',type=Path,help='Original checkout. Omit to replay the checked-in declared-name inventory.')
    p.add_argument('--out',default=ROOT,type=Path)
    a=p.parse_args()
    main(a.legacy,a.out)
