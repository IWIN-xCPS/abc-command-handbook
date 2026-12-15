"""Build a static website with one readable page per command and a shared reader."""
import argparse
from base64 import b64decode
from html import escape, unescape
import json
from pathlib import Path
import re
from urllib.parse import urlsplit
from preview import catalog, template, load

def write(path, text):
    path.write_text(text, encoding='utf8', newline='\n')

# Keep the text index usable while the interactive reader loads or if it fails to load.
STATIC_CSS="""
.static-reader :is(#skip, #hamb, #theme, #lang, nav, aside){display:none}
.static-reader .grid{display:block;max-width:960px}
.static-reader .command-list{columns:12rem;list-style:none;padding:0}
.static-reader .command-list li{break-inside:avoid}
.static-reader .command-list a{display:block;font-family:var(--mono)}
"""

def index_body(d, summary, links):
    parts=['<h1>ABC Command Handbook</h1><p>'+summary+'</p>',
           '<p><a href="#glossary">Glossary</a> · <a href="#paths">Learning paths</a> · '
           '<a href="#lab">Experiments</a> · <a href="#start">Run examples</a></p>',
           '<h2 id="index">Command index</h2><ul class="command-list">',
           *links, '</ul>',
           '<h2 id="start">Run examples</h2>'
           '<p>Extract <a href="examples.zip">examples.zip</a>, start <code>abc -s</code> '
           'in the extracted directory and follow a <a href="#paths">learning path</a>. '
           'Load <code>source abc.rc</code> before using shortcuts.</p>']
    for anchor,section in [('paths','paths'),('lab','labGuide'),('glossary','glossary')]:
        # These guides have their own h1 in the single-file reader.
        content=re.sub(r'(</?h)([1-5])>',lambda m:m[1]+str(int(m[2])+1)+'>',d[section]['en'])
        if anchor=='paths':
            content=content.replace('</h2>','</h2><p><a href="examples.zip">Download examples.zip</a> · <a href="#start">Run the examples</a></p>',1)
        parts.append(f'<section id="{anchor}">{content}</section>')
    return ''.join(parts)

def build_site(dest, base_url=None):
    # Never upload a directory containing stale files from another build.
    if dest.exists() and any(dest.iterdir()):
        raise ValueError('Choose an empty output directory for the website')
    if base_url:
        url=urlsplit(base_url)
        if url.scheme!='https' or not url.hostname or url.username or url.query or url.fragment:
            raise ValueError('Expected an HTTPS site URL without query or fragment')
        base_url=base_url.rstrip('/')+'/'
    d=catalog()
    html=template()
    payload=json.dumps(d, ensure_ascii=False, separators=(',',':')).replace('</','<\\/')
    (dest/'commands').mkdir(parents=True)
    write(dest/'ABC-Handbook.html',html.replace('/*CATALOG*/',payload))
    head,rest=html.split('<style>',1)
    styles,rest=rest.split('</style>',1)
    shell,script=rest.split('<script>',1)
    script=script.rsplit('</script>',1)[0]
    (dest/'examples.zip').write_bytes(b64decode(d['archive'],validate=True))
    write(dest/'handbook.css',styles+STATIC_CSS)
    script='document.documentElement.classList.remove("static-reader");\n'+script
    for name,label in [('index','Index'),('paths','Paths'),('lab','Lab'),('start','Run examples')]:
        shell=shell.replace(f'href="#{name}"></a>',f'href="#{name}">{label}</a>')
    write(dest/'handbook.js',script.replace('/*CATALOG*/',payload))
    write(dest/'icon.svg',re.search(r'<svg .*?</svg>',shell)[0].replace('<svg ','<svg xmlns="http://www.w3.org/2000/svg" ',1))
    ids=set(d['docs'])
    paths=[]
    def page(key, title, summary, body):
        prefix='../' if key else './'
        path='commands/'+key+'.html' if key else 'index.html'
        address=base_url+path if base_url and key else base_url
        if address: paths.append(address)
        def local_link(m):
            name=m[1]
            href='commands/'+name+'.html' if name in ids else 'index.html'+('' if name=='home' else '#'+name)
            return 'href="'+prefix+href+'"'
        meta=head.replace('<html lang="en">',f'<html lang="en" data-root="{prefix}" class="static-reader">')
        meta=meta.replace('<title>ABC Command Handbook</title>',f'<title>{escape(title)}</title>')
        meta+=f'<meta name="description" content="{escape(summary)}">\n'
        if address:meta+=f'<link rel="canonical" href="{escape(address)}">\n'
        meta+=f'<link rel="icon" href="{prefix}icon.svg"><link rel="stylesheet" href="{prefix}handbook.css">\n'
        # Before JavaScript loads, links and main content already work.
        markup=shell.replace('</article>',body+'</article>')
        markup=re.sub(r'href="#([a-z0-9_-]+)"',local_link,markup)
        write(dest/path,meta+markup+f'<script src="{prefix}handbook.js"></script></html>\n')
    links=[]
    for key in sorted(ids):
        assert re.fullmatch('[a-z0-9_-]+',key)
        doc=d['docs'][key]
        name=doc['name']
        links.append(f'<li><a href="#{key}">{escape(name)}</a></li>')
        body=doc['en']
        if 'class="language-abc"' in body:
            body=body.replace('<h2>Quick start</h2>', '<h2>Quick start</h2><p><a href="../examples.zip">Download examples.zip</a> · <a href="#start">Run the examples</a></p>',1)
        summary=unescape(re.sub('<[^>]+>','',body.split('<p>',1)[1].split('</p>',1)[0]))
        def image(m):
            svg=load('docs/en/figures/'+m[1]+'.svg')
            write(dest/(m[1]+'.svg'),svg)
            return f'src="../{m[1]}.svg"'
        body=re.sub(r'data-figure="([a-z0-9_-]+)\.svg"',image,body)
        page(key,name+' · ABC Command Handbook',summary[:210],body)
    summary=f'Search {len(ids)} Berkeley ABC commands for logic synthesis and formal verification. Includes examples, options and links to source code.'
    page(None,'ABC Command Handbook',summary,index_body(d,summary,links))
    if paths:
        write(dest/'sitemap.xml','<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+
              ''.join(f'<url><loc>{escape(url)}</loc></url>\n' for url in paths)+'</urlset>\n')
    print('Website built with',len(ids),'command pages and one offline download.')

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output',type=Path)
    parser.add_argument('--base-url',help='Published HTTPS URL for canonical links and sitemap')
    args=parser.parse_args()
    build_site(args.output,args.base_url)
