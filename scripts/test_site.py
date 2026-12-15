"""Exercise the offline site in a network-isolated Chromium context (Playwright)."""
from pathlib import Path
import hashlib, sys, zipfile
from preview import RC_DIGEST
from playwright.sync_api import sync_playwright

FILE=Path(sys.argv[1] if len(sys.argv)>1 else 'site/index.html')
def check(browser):
    ctx=browser.new_context(viewport={'width':1320,'height':930},offline=True)
    p=ctx.new_page()
    errors=[]
    p.set_default_timeout(6000)
    p.on('pageerror',lambda e:errors.append(str(e)))
    p.on('request',lambda r:errors.append(r.url[:100]) if r.url.startswith(('http:','https:')) else None)
    # Observe writes without touching the system clipboard.
    p.add_init_script('''Object.defineProperty(navigator, "clipboard", {value: {
      writeText: async value=>{ window.copiedExample=value }
    }})''')
    p.goto(FILE.resolve().as_uri())
    p.wait_for_function('document.querySelector("h1")!==null')
    def go(k):
        p.evaluate('k=>go(k)',k)
        p.wait_for_function('k=>key===k',arg=k)
    assert p.evaluate("""()=>raw.size===917&&resolve.size===909&&unavailable.size===8&&
      [...raw].every(n=>unavailable.has(n)?route(n)==='audit':keys.has(route(n))&&route(n)===resolve.get(n))&&
      D.items.every(r=>[r.name,...r.other_names.split(' ').filter(Boolean)].every(n=>route(n)===r.id))&&
      D.aliases.every(a=>a.unresolved||route(a.name)===resolve.get(a.canonical))""")
    assert p.evaluate("""()=>[...resolve].every(([n,k])=>match(n+' -v demo.blif')[0]?.id===k)
      &&match('abc 02> &if -K 4')[0]?.id==='gia-if'&&match('rw -z')[0]?.id==='rewrite'""")
    assert p.locator('html').get_attribute('lang')=='en'
    assert p.locator('#lang').inner_text()=='中文'
    assert p.evaluate("key==='home'")
    p.locator('#query').fill('counterexample')
    for _ in range(2):
        p.locator('#lang').click()
        assert p.locator('#query').input_value()=='counterexample'
        assert p.locator('#hits').is_visible()
    p.locator('#query').press('Enter')
    p.wait_for_selector('#iq')
    assert 1<p.locator('#results tbody tr').count()<827
    go('home')
    p.locator('.directory a[href="#index"]').click()
    p.wait_for_selector('#iq')
    assert p.locator('#iq').input_value()=='' and p.locator('#results tbody tr').count()==827
    p.go_back()
    p.wait_for_selector('#query')
    p.go_back()
    p.wait_for_selector('#iq')
    assert p.locator('#iq').input_value()=='counterexample'
    for phrase,expected in [('fpga mapping','if'),('map to luts','if'),('fpga 映射','if'),('read verilog','read_verilog')]:
        go('home')
        p.locator('#query').fill(phrase)
        p.locator('#query').press('Enter')
        p.wait_for_selector('#iq')
        assert not p.locator('article .unresolved').count()
        assert p.locator('#results tbody tr td:first-child a').first.get_attribute('href')=='#'+expected
        p.locator('#iq').press('Enter')
        assert p.evaluate('linkKey(document.activeElement)')==expected
        go('rewrite')
        p.locator('#search').fill(phrase)
        p.locator('#search').press('Enter')
        p.wait_for_selector('#iq')
        assert p.locator('#iq').input_value()==phrase
        p.locator('#resetIndex').click()
        assert p.locator('#search').input_value()=='' and p.locator('#results tbody tr').count()==827
    assert p.evaluate("searchIntent('fpga -h').missing==='fpga' && searchIntent('map -a').target==='map'")
    go('home')
    p.locator('#query').fill('&if -K 4')
    p.locator('#query').press('Enter')
    p.wait_for_function("key==='gia-if'")
    def check_directory():
        assert p.evaluate("""()=>{
          const groups=[...nav.querySelectorAll('#list details')];
          const links=[...nav.querySelectorAll('#list [data-cmd]')];
          const ids=new Set(links.map(a=>a.dataset.cmd));
          return groups.length===new Set(D.items.map(r=>r.group)).size &&
            links.length===keys.size && ids.size===keys.size &&
            links.every(a=>keys.has(a.dataset.cmd)&&linkKey(a)===a.dataset.cmd &&
              keys.get(a.dataset.cmd).group===a.closest('details').querySelector('summary').title) &&
            groups.every(g=>Number(g.querySelector('summary small').textContent)===g.querySelectorAll('a').length)
        }""")
    check_directory()
    p.locator('#showCore').click()
    assert p.evaluate("""()=>[...nav.querySelectorAll('#list [data-cmd]')].map(a=>a.dataset.cmd).join()===D.core.join()""")
    p.locator('#showAll').click()
    check_directory()
    p.locator('#search').fill('a')
    assert p.evaluate("match('a').length>32 && match('a').length===nav.querySelectorAll('#list [data-cmd]').length")
    p.locator('#search').fill('')
    assert p.evaluate('''()=>{
        const item=$('#list a.current'), rect=item.getBoundingClientRect();
        return item.contains(document.elementFromPoint(rect.x+20,rect.y+rect.height/2))
    }''')
    p.locator('#list summary[title="Word level"]').click()
    p.locator('#list [data-cmd="word-read"]').click()
    p.wait_for_function("key==='word-read'")
    assert p.locator('#list details[open] a[aria-current="page"]').count()==1
    p.locator('#lang').click()
    check_directory()
    p.locator('#lang').click()
    go('gia-if')
    for expected in ('zh-CN','en'):
        p.locator('#lang').click()
        p.reload()
        p.wait_for_function("key==='gia-if' && document.querySelector('h1')?.textContent==='&if'")
        assert p.locator('html').get_attribute('lang')==expected
        assert p.locator('article h2').first.inner_text()==('何时用' if expected=='zh-CN' else 'When to use')
    for i in range(2):
        assert p.evaluate('zh')==bool(i)
        reports=p.evaluate(r"""()=>{
          const bad=[];
          for(const k of D.order){
            
            try{render(k)}catch(err){bad.push([k,err.message]);continue}
            const r=keys.get(k);
            const fail=s=>bad.push([k,s]);
            if(art.querySelectorAll('h2').length!==6||art.querySelector('h1').textContent!==r.name)fail('heading');
            if(art.querySelectorAll('.sample').length!==+r.examples)fail('run count');
            for(const ex of art.querySelectorAll('.sample')){
              window.copiedExample=null;
              ex.querySelector('.copy').click();
              if(window.copiedExample!==ex.querySelector('pre code').textContent)fail('copy');
            }
            for(const a of art.querySelectorAll('a')){
              const u=a.getAttribute('href');
              if(u.startsWith('#')&&!keys.has(u.slice(1))&&!['#index','#glossary','#lab','#start','#paths'].includes(u))fail(u);
              if(!u.startsWith('#')&&!u.startsWith('https://'))fail(u);
            }
            if(art.querySelector('script,iframe,object,form,img:not([src^="data:image/"])'))fail('external markup');
            const spec=D.diagrams.pages[k], diagram=art.querySelector('.walkthrough');
            if(!!spec!==!!diagram)fail('diagram presence');
            if(spec){
              if(spec.flow){
                const cmds=[...diagram.querySelectorAll('li code')].map(el=>el.textContent);
                const alias=D.aliases.find(a=>a.name===r.name);
                if(cmds.join('; ')!==alias.expansion)fail('script order');
              }else if(spec.comparison){
                const [title,note]=spec.comparison[+zh];
                if(diagram.querySelector('strong').textContent!==title ||
                    diagram.querySelector('figcaption').textContent!==note ||
                    diagram.querySelectorAll('button svg').length!==2)fail('paired diagrams');
              }else if(diagram.querySelectorAll('li svg').length!==3 ||
                  [...diagram.querySelectorAll('li b')].some((b,i)=>b.textContent!==spec.labels[+zh][i]))fail('diagram labels');
              if(core.has(k)){
                const buttons=diagram.querySelectorAll('button');
                if(buttons.length!==2)fail('missing case selectors');
                const current=()=>diagram.querySelector(spec.comparison?'button[aria-pressed=true] svg':'.casePanel svg');
                const firstChart=current().innerHTML;
                for(const i of [1,0]){
                  buttons[i].click();
                  const chart=current();
                  if(!chart.childElementCount || (chart.innerHTML===firstChart)!==(i===0))fail('case drawing');
                  if(buttons[i].getAttribute('aria-pressed')!=='true'||
                    diagram.querySelector('p').textContent!==D.diagrams.cases[k][1+Number(zh)][i])fail('case');
                }
              }
            }
            if(r.tier==='A'&&!art.querySelector('button[aria-pressed],input[type="range"],.tutorial, [class^=tut]'))fail('interaction');
            if(document.body.scrollWidth>innerWidth+1)fail('width')
          }
          render();return bad
        }""")
        assert not reports, reports[:14]
        for k in ['start','glossary','paths','lab','audit','versions','index']:
            go(k)
            assert p.locator('h1').count()==1 and not p.locator('article a[href$=".md"]').count(),k
        assert p.locator('#results tr').count()==828
        p.locator('#tier').select_option('C')
        p.locator('#st').select_option('conditional')
        matches=p.locator('#results tr').count()
        assert 1<matches<828
        p.locator('#lang').click()
        assert p.locator('#results tr').count()==matches
        p.locator('#results tbody a').first.click()
        p.wait_for_function("keys.has(key)")
        p.go_back()
        p.wait_for_function("key==='index'&&document.querySelector('#tier')?.value==='C'")
        assert p.locator('#results tr').count()==matches
        p.locator('#lang').click()
        p.locator('#resetIndex').click()
        assert p.locator('#results tr').count()==828
        p.locator('#search').fill('反例')
        p.locator('#search').press('Enter')
        p.wait_for_function("key==='index'&&document.querySelector('#iq')?.value==='反例'")
        p.locator('#resetIndex').click()
        p.locator('#search').fill('')
        for name,missing in p.evaluate('[...unavailable]'):
            for control,where in [('#iq','#results'),('#search','#list')]:
                p.locator(control).fill(name)
                msg=p.locator(where+' .unresolved').inner_text()
                assert name in msg and all(x in msg for x in missing.split()),(name,msg)
        p.locator('#search').press('Enter')
        p.wait_for_function("key==='audit'")
        assert p.locator('article .unresolved').count()==1
        p.locator('#search').fill('')
        go('index')
        p.evaluate("location.hash='unlisted-query'")
        p.wait_for_function("document.querySelector('#iq')?.value==='unlisted-query'")
        assert p.locator('#results tr').count()==0
        p.locator('#iq').fill('')
        go('index')
        p.locator('#st').select_option('conditional')
        assert p.locator('#results tr').count()==p.evaluate("count('conditional')+1")
        p.locator('#st').select_option('')
        p.locator('#tier').select_option('visual')
        assert p.locator('#results tbody tr').count()==p.evaluate("Object.keys(D.diagrams.pages).length+11")
        p.locator('#tier').select_option('A')
        assert p.locator('#results tr').count()==12
        p.locator('#tier').select_option('')
        p.locator('#iq').fill('反例' if i else 'counterexample')
        assert p.locator('#results tr').count()>10
        p.locator('#iq').fill('')
        for query,k in [('rwz','rewrite'),('&if -K 4','gia-if'),('rw -z','rewrite'),('sat -h','sat'),('%read foo.v','word-read'),('&if','gia-if'),('|read','pla-read'),('%read','word-read'),('@blast','sn-blast'),('read_blif','read_blif')]:
            p.locator('#search').fill(query)
            p.locator('#search').press('Enter')
            p.wait_for_function('k=>key===k',arg=k)
        p.locator('#search').fill('')
        p.locator('.log').first.click()
        assert p.locator('.result').first.is_visible()
        for _ in range(2):
            p.locator('#lang').click()
            assert p.locator('.result').first.is_visible()
        go('versions')
        assert [s.split()[-1] for s in p.locator('#diff h2').all_text_contents()]==['71','3']
        p.locator('#ver').select_option('old')
        assert p.locator('.oldGrid > *').count()==849
        go('lab')
        assert p.locator('#run2 option').count()==64
        assert p.evaluate("""()=>{
          let seen=0;
          for(const option of $('#design').options){
            $('#design').value=option.value;$('#design').onchange();
            for(const item of $('#which').options){
              $('#which').value=item.value;$('#which').onchange();
              const r=dataFor(option.value,item.value);
              if($('.capture code').textContent!==r.local)return false;
              seen++;
            }
          }
          for(const [i,r] of D.tutorials.runs.entries()){
            $('#run2').value=i;$('#run2').onchange();
            if($('#log2 code').textContent!==r.local)return false;
            seen++;
          }
          return seen===169
        }""")
        for _ in range(2):
            p.locator('#lang').click()
            assert p.locator('#run2').input_value()=='63'
        go('paths')
        assert p.locator('article .snippet').count()==9
        assert p.evaluate("""()=>[...art.querySelectorAll('.snippet')].every(card=>{
          window.copiedExample=null;card.querySelector('.snippet-copy').click();
          return card.querySelector('code').textContent===window.copiedExample
        })""")
        go('start')
        p.locator('#firstRun .snippet-copy').click()
        assert p.evaluate('window.copiedExample')=='read examples/pilot.blif\nstrash\nprint_stats\nbalance\nprint_stats\ncec examples/pilot.blif'
        with p.expect_download() as download:
            p.locator('article button').first.click()
        with zipfile.ZipFile(download.value.path()) as z:
            assert z.testzip() is None and {'examples/pilot.blif','examples/lab/products.v','ABC-COPYRIGHT.txt','LICENSE'}<=set(z.namelist())
            assert hashlib.sha256(z.read('abc.rc')).hexdigest()==RC_DIGEST
            required=p.evaluate(r'''()=>[...D.tests.map(t=>t.code),...D.lab.runs.map(r=>r.local),...D.tutorials.runs.map(r=>r.local)]
              .flatMap(s=>s.match(/examples\/[\w./-]+/g)||[])''')
            assert not set(required)-set(z.namelist())
        p.locator('#theme').click()
        p.set_viewport_size({'width':365,'height':780})
        go('strash')
        p.locator('.caseChoice button').last.click()
        for _ in range(2):
            p.locator('#lang').click()
            assert p.locator('.caseChoice button').last.get_attribute('aria-pressed')=='true'
        for k in p.evaluate('D.core')+['start','index','paths','versions','lab','gia-eslim2','pla-write','word-ps','word-ufar','espresso','gia-brecover']:
            go(k)
            assert p.evaluate('document.body.scrollWidth<=innerWidth+1'),k
        p.locator('#hamb').click()
        assert p.locator('nav').is_visible()
        p.wait_for_function("document.activeElement===search")
        p.keyboard.press('Escape')
        p.set_viewport_size({'width':1320,'height':930})
        p.locator('#lang').click()
    # A language switch must keep the selected evidence, even for different verdicts.
    go('pdr')
    p.locator('.tu-evidence summary').click()
    for i,case in enumerate(['safe','unsafe','two','three']):
        p.locator('.tu-evidence .tu-options button').nth(i).click()
        expected=p.evaluate("c=>D.tutorials.runs.find(r=>r.design==='pdr' && r.case===c)",case)
        p.locator('#lang').click()
        assert p.locator('.tu-evidence').evaluate('e=>e.open')
        assert p.locator('.tu-evidence .snippet code').text_content()==expected['local']
        assert p.locator('.tu-evidence .tu-record > pre').text_content()==expected['output']
    p.set_viewport_size({'width':365,'height':780})
    go('resyn2')
    p.locator('.zoom').click()
    p.locator('.plot').evaluate('e=>e.scrollLeft=75')
    p.locator('#lang').click()
    assert p.locator('.plot.magnified').evaluate('e=>e.scrollLeft')==75
    assert not errors,errors[:6]
    ctx.close()
    print('Offline site passed 1654 command views, mobile layouts, routes, filters, downloads and language switches.')

with sync_playwright() as engine:
    browser=engine.chromium.launch(args=['--disable-background-networking','--disable-component-update','--disable-sync','--no-first-run'])
    try:
        check(browser)
    finally:
        browser.close()
