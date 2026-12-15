"""Offline editorial and structural checks. Supply --source for exact source validation."""
import argparse, csv, json, re, subprocess, sys, hashlib
from collections import Counter
from pathlib import Path
from reference import (ROOT, CORE, ADVANCED, index, guide, notes, aliases, HANDLERS,
                       BASE, data, records, build, state, help_flags, extended, results,
                       FRONTENDS, SYNTAX, VALUE_TYPE, usage, USAGE)
from sources import extract
from languages import switch
from diagrams import library, sync
from reference_runs import check as safe_recipe, verify_result, select

SECTIONS={
 'zh':['何时用','快速上手','工作原理','参数','易错点','源码与延伸阅读'],
 'en':['When to use','Quick start','How it works','Options','Pitfalls','Source and further reading']}
LINK=re.compile(r'\]\(([^)\s]+)\)')
BLOCK=re.compile(r'```abc\n(.*?)\n```',re.S)
OPTION=re.compile(r'^\|\s*`(-(?:-[\w-]+|[a-zA-Z0-9/]))(?=[ `])',re.M)

def check_links(p,s,src,cache):
    links=LINK.findall(s)
    for url in links:
        if url.startswith(BASE):
            path,_,anchor=url[len(BASE):].partition('#L')
            if src:
                if path not in cache:cache[path]=len((src/path).read_bytes().splitlines())
                limits=list(map(int,(anchor or '1').split('-L')))
                assert 0<min(limits)<=max(limits)<=cache[path],(p,url)
        elif url.startswith(('https://','http://','#')):continue
        else:
            file=(p.parent/url.split('#')[0]).resolve()
            assert file.is_relative_to(ROOT.resolve()) and file.is_file(),(p,url)
    return sorted(links)

def verify_names():
    listed=records('builtins')
    resolved={r['name']:r['canonical'] for r in listed}
    assert len(resolved)==len(listed)==814
    assert len(records('aliases'))==len(aliases)==112
    assert len(set(resolved)&set(aliases))==9
    missing=set()
    for name,r in aliases.items():
        if r['unresolved']:
            missing.add(name)
            assert not set(r['unresolved'].split())&set(resolved)
        else:
            assert resolved.setdefault(name,r['canonical'])==r['canonical'],name
    assert len(missing)==8 and not missing&resolved.keys()
    expected={}
    for name,r in index.items():
        for key in [name,*r['other_names'].split()]:
            assert key not in expected,key
            expected[key]=name
    assert expected==resolved and len(resolved)==909
    assert len(records('index'))==len(records('catalog'))==len(index)
    for row in records('catalog'):
        n=row['name']
        assert row['id']==index[n]['id'] and row['alternate_names']==index[n]['other_names']
        assert state(n)==row['verification']
    return resolved

def parser_flags(n):
    if n in FRONTENDS:
        return set(re.findall(r'(?m)^\s*(--[\w-]+|-[a-zA-Z])',USAGE[n]['response']))
    flags={'-'+k for k in HANDLERS[n]['options']}
    if n in extended:flags.add('-/')
    return flags

def verify_parsers(src):
    assert len(parser_flags('%ufar'))==32 and len(parser_flags('espresso'))==11
    if src:
        text=(src/FRONTENDS['%ufar'][0]).read_text(encoding='utf8')
        body=text.split('static void Ufar_AddOptions(',1)[1].split('static void Ufar_ApplyOptions(',1)[0]
        assert set(re.findall(r'opt_mgr\.AddOpt\("([^"]+)"',body))==parser_flags('%ufar')
        text=(src/FRONTENDS['espresso'][0]).read_text(encoding='latin1')
        spec=re.search(r'const char \*spec = "([^"]+)"',text).group(1)
        assert {'-'+k for k in spec if k!=':'}==parser_flags('espresso')
    for n in guide:
        if not HANDLERS[n]['options']:continue
        line=SYNTAX.get(n,next((s for s in usage(n) if s.lower().startswith('usage')),''))
        groups=re.findall(r'(?:^|[ \[])-([A-Za-z0-9/]+)(?=[ ,\]\[<>]|$)',line)
        assert {'-'+c for c in ''.join(groups)}<=parser_flags(n),(n,line)
        if n in SYNTAX:assert {'-'+c for c in ''.join(groups)}==parser_flags(n),n

def verify_commands(code,resolved):
    for line in code.splitlines():
        if not line.strip():continue
        name,*args=line.split()
        if name not in resolved:continue
        n=resolved[name]
        flags=parser_flags(n)
        if not flags:continue
        for arg in args:
            if re.fullmatch(r'-(?:[a-zA-Z/]|-[\w-]+)',arg):
                assert arg in flags,(n,arg,line)

def verify(src):
    sync()
    build(True)
    from preview import example_files,local_script
    paths,_=example_files()
    if src:assert (src/'abc.rc').read_bytes().replace(b'\r\n',b'\n')==(ROOT/'abc.rc').read_bytes().replace(b'\r\n',b'\n')
    for record in [*data('experiments.json')['runs'],*data('tutorials.json')['runs']]:
        code=local_script(record['script'],paths)
        assert code.startswith('source abc.rc\n')
        safe_recipe(code)
    paths_by_language=[BLOCK.findall((ROOT/'docs'/lang/'paths.md').read_text(encoding='utf8')) for lang in SECTIONS]
    assert paths_by_language[0]==paths_by_language[1] and len(paths_by_language[0])==9
    for code in paths_by_language[0]:safe_recipe(code)
    lab_by_language=[BLOCK.findall((ROOT/'docs'/lang/'experiments.md').read_text(encoding='utf8')) for lang in SECTIONS]
    assert lab_by_language[0]==lab_by_language[1] and len(lab_by_language[0])==1
    safe_recipe(lab_by_language[0][0])
    resolved=verify_names()
    verify_parsers(src)
    assert len(index)==len(set(r['id'].casefold() for r in index.values()))==827
    assert len(guide)==len(notes)==777 and len(CORE)==50
    assert len(records('builtins'))==814 and len(aliases)==112
    assert len(data('usage.json'))==795 and len(extended)==3
    assert len(set(x['name'] for x in records('reference/previous')))==849
    assert set(HANDLERS)==set(index)
    assert Counter(r['kind'] for r in index.values())=={'builtin':799,'script':28}
    assert Counter(r['tier'] for r in records('catalog'))=={'A':11,'B':732,'C':84}
    migration=records('migration')
    assert len(migration)==len({r['path'] for r in migration})==591
    assert Counter(r['route'] for r in migration)=={'primary':539,'merge':43,'hold':9}
    assert len(records('duplicates'))==42 and len(records('unresolved'))==9
    assert not records('missing') and len(records('old-gaps'))==288
    assert all(r['status']=='bilingual' and not r['missing_languages'] for r in index.values())
    summary=json.loads((ROOT/'data/summary.json').read_text(encoding='utf8'))
    assert summary['status']=={'bilingual':827,'missing':0} and summary['filled']==288
    groups=records('coverage')
    assert {g['group']:int(g['bilingual']) for g in groups}==Counter(r['group'] for r in index.values())
    assert all(int(g['without_page'])==0 and g['canonical']==g['bilingual'] for g in groups)
    for r in records('builtins'):
        assert index[r['canonical']]['id']==r['id']
    for r in aliases.values():
        if not r['unresolved']:assert r['canonical'] in index
    from option_effects import verify_effects, UNUSED, correction
    bodies=None
    if src:
        extracted,bodies=extract(src,True)
        assert extracted==data('handlers.json')
    verify_effects(HANDLERS,bodies,src)
    cache={}
    testcases={}
    for file in ('pilot','core-mapping','core-flows','core-opt'):
        for r in data(file+'.json'):
            testcases.setdefault(r['id'],{})[int(r['example'])]=r['code']
    assert select().keys()==results.keys()
    for n,r in results.items():
        verify_result(n,r)
        safe_recipe(r['code'])
        assert r['output'] and 'failed' not in r
        testcases[index[n]['id']]={1:r['code']}
    assert len(results)==544 and len(testcases)==594
    assert 'Falsified by UIF (SAT)' in results['%ufar']['output']
    for n in guide:verify_commands(guide[n]['code'],resolved)
    for cases in testcases.values():
        for code in cases.values():verify_commands(code,resolved)
    expected={r['id']+'.md' for r in index.values()}
    for lang in SECTIONS:
        directory=ROOT/'docs'/lang/'commands'
        assert {p.name for p in directory.glob('*.md')}==expected
        for page in (directory.parent).glob('*.md'):
            source=page.read_text(encoding='utf8')
            assert source.split('\n\n')[1]==switch(lang,page.name),page
            check_links(page,source,src,cache)
    counts=Counter()
    for n,r in index.items():
        k=r['id']
        pairs=[]
        for lang,sections in SECTIONS.items():
            f=ROOT/'docs'/lang/'commands'/(k+'.md')
            s=f.read_text(encoding='utf8')
            assert s.startswith('# `'+n+'`\n'),f
            assert re.findall(r'^## (.+)$',s,re.M)==sections,f
            assert s.count('```')%2==0 and '\ufffd' not in s,f
            assert bool(re.search(r'^!\[',s,re.M))==(n in ADVANCED or k in library()['pages']),f
            letters=OPTION.findall(s)
            for alias in r['other_names'].split():
                assert re.search(r'`'+re.escape(alias)+r'(?:`| = )',s),(n,alias,lang)
            expected_options=parser_flags(n)
            if n in guide and n not in FRONTENDS:
                expected_options.update('-'+x for x in help_flags(n))
            for (cmd,flag),typ in VALUE_TYPE.items():
                if n==cmd:assert f'`-{flag} {typ}`' in s,(n,flag)
            assert set(letters)==expected_options and len(set(letters))==len(letters),(n,set(letters)^expected_options)
            for cmd,flag in UNUSED:
                if cmd==n and n in guide:
                    row=next(l for l in s.splitlines() if re.match(r'^\| \x60-'+flag+r'[\x60 ]',l))
                    assert correction(n,flag,lang) in row,(n,flag)
            if n=='read_lib':assert '<file> [file2]' in s
            assert '开关类参数每用一次' not in s and 'Each use of a toggle' not in s
            links=check_links(f,s,src,cache)
            assert any(x.startswith(BASE) for x in links),f
            code=BLOCK.findall(s)
            assert code==[v for _,v in sorted(testcases.get(k,{}).items())],f
            if state(n)=='conditional':assert guide[n]['code'] in s,f
            alternate=switch(lang,f.name,True)
            assert s.split('\n\n')[1]==alternate,f
            links.remove(LINK.search(alternate)[1])
            pairs.append((links,letters,code))
        assert pairs[0]==pairs[1],n
        counts.update({'pages':1,'examples':len(code),'option_rows':len(letters),'source_links':sum(l.startswith(BASE) for l in links)})
    for f in [*ROOT.glob('*.md'),*(ROOT/'reports').glob('*.md')]:
        check_links(f,f.read_text(encoding='utf8'),src,cache)
    for name in ('README','CONTRIBUTING','reports/coverage','reports/reproduction','reports/inventory'):
        english=ROOT/(name+'.md')
        chinese=ROOT/(name+('.zh.md' if name=='reports/inventory' else '.zh-CN.md'))
        en=english.read_text(encoding='utf8')
        zh=chinese.read_text(encoding='utf8')
        assert '[简体中文]('+chinese.name+')' in en and '[English]('+english.name+')' in zh
        assert BLOCK.findall(en)==BLOCK.findall(zh)
        assert not re.search(r'[\u4e00-\u9fff]',en.replace('[简体中文]','').replace('**中文**','')),english
        if name=='reports/reproduction':
            assert BLOCK.findall(en)
        if name=='README':
            for text,language in ((en,'en'),(zh,'zh')):
                assert f'(docs/{language}/index.md)' in text
                assert f'(docs/assets/reader-{language}.png)](docs/{language}/commands/gia-if.md)' in text
                for page,anchor in re.findall(r'\]\(([^)#]+\.md)#([^)]+)\)',text):
                    headings=(ROOT/page).read_text(encoding='utf8').splitlines()
                    assert any(line.lstrip('# ').lower().replace(' ','-')==anchor
                               for line in headings if line.startswith('#')), (page,anchor)
    for k,total in [('experiments',105),('tutorials',64)]:
        d=data(k+'.json')
        assert len(d['runs'])==len(set((r['design'],r['case']) for r in d['runs']))==total
    print('Per language',dict(counts))
    for args in (['test_diagrams.py'],['check_core.py'],['test_reference.py'],['comparisons.py'],['tutorial_pages.py','--check']):
        subprocess.run([sys.executable,'-X','utf8',*args],cwd=ROOT/'scripts',check=True)

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--source',type=Path)
    verify(p.parse_args().source)
