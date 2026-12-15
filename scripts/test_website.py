"""Check the project subpath with a loopback-only server and browser."""
from base64 import b64decode
import csv
import re
import sys
from html import unescape
from pathlib import Path
from urllib.parse import urlsplit, unquote
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from threading import Thread
from functools import lru_cache
from xml.etree import ElementTree
from playwright.sync_api import sync_playwright

ROOT=Path(sys.argv[1]).resolve()
PREFIX='/abc-command-handbook/'

class Files(SimpleHTTPRequestHandler):
    def translate_path(self, path):
        name=unquote(urlsplit(path).path)
        target=(ROOT/name.removeprefix(PREFIX)).resolve()
        if not name.startswith(PREFIX) or not target.is_relative_to(ROOT):
            return str(ROOT/'no-such-page')
        return str(target)

    def log_message(self,*args):
        pass

@lru_cache(maxsize=None)
def valid_link(folder,url):
    link=urlsplit(url)
    f=(folder/unquote(link.path)).resolve()
    if link.scheme or link.netloc or not f.is_relative_to(ROOT) or not f.is_file():
        return False
    return not link.fragment or f'id="{link.fragment}"' in f.read_text(encoding='utf8')


def check_files():
    with (Path(__file__).resolve().parents[1]/'data/catalog.csv').open(encoding='utf-8-sig') as f:
        names={row['id']:row['name'] for row in csv.DictReader(f)}
    paths=list((ROOT/'commands').glob('*.html'))
    assert len(paths)==len(names)==827
    home=(ROOT/'index.html').read_text(encoding='utf8')
    for url in re.findall(r'(?:href|src)="([^"]+)"',home):
        if not url.startswith('https://'):
            assert valid_link(ROOT,url),url
    illustrated=0
    for page in paths:
        body=page.read_text(encoding='utf8')
        assert f'commands/{page.name}"' in home,page
        assert '<title>'+names[page.stem]+' · ' in unescape(body),page
        assert body.count('<h2>')==6 and '<meta name="description"' in body,page
        source=Path(__file__).resolve().parents[1]/'docs/en/figures'/(page.stem+'.svg')
        if source.is_file():
            illustrated+=1
            assert f'src="../{source.name}"' in body,page
            assert (ROOT/source.name).read_text(encoding='utf8')==source.read_text(encoding='utf8'),page
        else:
            assert '<img ' not in body,page
        for url in re.findall(r'(?:href|src)="([^"]+)"',body):
            if url.startswith('https://'):continue
            assert valid_link(page.parent,url),(page,url)
    assert illustrated==797,illustrated
    sitemap=ROOT/'sitemap.xml'
    if sitemap.exists():
        urls={x.text for x in ElementTree.parse(sitemap).iterfind('.//{*}loc')}
        assert len(urls)==828
        for path in paths+[ROOT/'index.html']:
            address=re.search(r'rel="canonical" href="([^"]+)"',path.read_text(encoding='utf8'))[1]
            assert address in urls,path
    print('Verified 827 static command pages, metadata and local resources.',flush=True)

def static_reader(browser):
    p=browser.new_page(offline=True,java_script_enabled=False,viewport={'width':360,'height':765})
    p.set_default_timeout(5000)
    p.goto((ROOT/'commands/gia-if.html').as_uri())
    assert p.locator('article h1').inner_text()=='&if'
    assert not p.locator('#hamb').is_visible() and not p.locator('#search').is_visible()
    assert all(p.locator('header a').all_text_contents())
    p.locator('article a[href$="#glossary"]').first.click()
    assert p.locator('#glossary:target h2').is_visible()
    p.locator('#topIndex').click()
    assert p.locator('#index:target').is_visible()
    p.locator('.command-list a[href$="/rewrite.html"]').click()
    assert p.locator('article h1').inner_text()=='rewrite'
    p.goto((ROOT/'commands/strash.html').as_uri())
    assert p.locator('article img[src$="/strash.svg"]').evaluate('el=>el.complete&&el.naturalWidth>0')
    p.close()
    print('Static command navigation and glossary passed with JavaScript disabled.')

def browse(browser):
    ctx=browser.new_context(service_workers='block',viewport={'width':1340,'height':960})
    errors=[]
    def serve(route):
        url=route.request.url
        if url.startswith(BASE):
            return route.continue_()
        errors.append(url)
        route.abort()
    ctx.route('**/*',serve)
    p=ctx.new_page()
    p.on('pageerror',lambda err:errors.append(str(err)))
    p.set_default_timeout(5000)
    p.goto(BASE)
    def at(k):
        p.wait_for_function('k=>key===k',arg=k)
        if k not in ('home','paths','index'):
            assert p.url==BASE+'commands/'+k+'.html',p.url
    at('home')
    assert not errors,errors
    assert p.locator('#lang').inner_text()=='中文'
    assert b64decode(p.evaluate('D.archive'))==(ROOT/'examples.zip').read_bytes()
    assert p.evaluate("match('reduce logic depth')[0].id==='balance' && match('等价验证')[0].id==='cec'")
    p.keyboard.press('/')
    box=p.locator('#query')
    assert box.evaluate('el=>document.activeElement===el')
    box.fill('xyzzy-unlisted')
    assert 'No match' in p.locator('#hits').inner_text()
    box.fill('&if -K 4')
    assert p.locator('#hits').evaluate('''el=>{
        const b=el.getBoundingClientRect();
        for(let y=b.top+12;y<b.bottom-2;y+=12){
            if(!el.contains(document.elementFromPoint(b.right-34,y)))return false;
        }
        return true
    }'''), 'Another link covers the suggestions'
    box.fill('abc 01> &if -K 4')
    box.press('Enter')
    at('gia-if')
    p.reload()
    at('gia-if')
    assert p.locator('article h1').inner_text()=='&if'
    p.locator('article button').filter(has_text='K = 4').first.click()
    assert p.locator('article button[aria-pressed=true]').filter(has_text='K = 4').count()
    p.go_back()
    at('home')
    p.go_forward()
    at('gia-if')
    p.locator('.brand').click()
    at('home')
    box.fill('rwz')
    box.press('ArrowDown')
    box.press('Enter')
    at('rewrite')
    p.locator('.brand').click()
    p.locator('.course').nth(1).click()
    at('paths')
    assert 'FPGA' in p.evaluate('document.activeElement.textContent')
    assert p.evaluate("document.activeElement===document.querySelectorAll('article h2')[5]")
    p.keyboard.press('Tab')
    assert p.evaluate("document.activeElement===document.querySelectorAll('article .snippet-copy')[5]")
    desktop=p.viewport_size
    p.set_viewport_size({'width':365,'height':800})
    tools=p.locator('article .snippet + .example-links')
    assert tools.locator('a').get_attribute('href').endswith('#start')
    with p.expect_download() as download:
        tools.locator('button').click()
    assert download.value.path().read_bytes()==(ROOT/'examples.zip').read_bytes()
    p.set_viewport_size(desktop)
    p.locator('.brand').click()
    p.locator('#theme').click()
    p.locator('#lang').click()
    p.reload()
    at('home')
    assert p.locator('html').get_attribute('lang')=='zh-CN'
    assert p.locator('html').get_attribute('data-theme')=='dark'
    for width in [320,375,768,1080]:
        p.set_viewport_size({'width':width,'height':830})
        assert p.evaluate('document.body.scrollWidth<=innerWidth+1'),width
    box.fill('反例')
    assert p.locator('#hits a').first.get_attribute('href').endswith('/commands/sat.html')
    box.press('Escape')
    with p.expect_download() as event:
        p.locator('.offline').click()
    assert event.value.path().read_bytes()==(ROOT/'ABC-Handbook.html').read_bytes()
    p.locator('.task a').first.click()
    at('read')
    p.reload()
    at('read')
    assert p.locator('article h2').first.inner_text()=='何时用'
    assert p.locator('#list [data-cmd]').count()==827
    assert p.locator('#list [data-cmd="word-read"]').get_attribute('href')==BASE+'commands/word-read.html'
    p.locator('#search').fill('rw -z')
    p.locator('#search').press('Enter')
    at('rewrite')
    assert not errors,errors[:5]
    ctx.close()
    local=browser.new_page(offline=True)
    local.goto((ROOT/'index.html').as_uri())
    local.locator('#query').fill('rwz')
    local.locator('#query').press('Enter')
    local.wait_for_function("key==='rewrite'")
    local.close()
    print('Hosted navigation, search, deep links, course jumps, mobile layout, language, theme and download passed.')

if __name__=='__main__':
    check_files()
    with ThreadingHTTPServer(('127.0.0.1',0),Files) as server:
        host,port=server.server_address
        BASE=f'http://{host}:{port}'+PREFIX
        thread=Thread(target=server.serve_forever,daemon=True)
        thread.start()
        try:
            with sync_playwright() as engine:
                browser=engine.chromium.launch()
                try:
                    static_reader(browser)
                    browse(browser)
                finally:browser.close()
        finally:
            server.shutdown()
            thread.join()
