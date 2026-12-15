"""Match help entries against the option parser in the fixed source snapshot."""
from sources import ROOT,CORE,records
import re,json,csv
from collections import Counter,defaultdict
def data(f):return json.loads((ROOT/'data/evidence'/f).read_text(encoding='utf8'))
HANDLERS=data('handlers.json')['handlers']
USAGE=data('usage.json')
def norm(s):return ' '.join(s.split()).strip().rstrip('.')
def usage(n):
    answer=USAGE.get(n,{}).get('response','')
    return [norm(s) for s in answer.splitlines() if s.strip()]
def split_hint(txt):
    s=re.split(r'(?i)\s*\[\s*default\s*(?:=|:|is)\s*',txt,maxsplit=1)
    return norm(s[0]),s[1].split(']')[0].strip() if len(s)>1 else ''
def help_flags(n):
    rows={}
    for l in usage(n):
        m=re.match(r'^-([a-zA-Z0-9])(?:\s*([^:]{0,25}?))?\s*:\s*(.+)$',l)
        if not m:m=re.match(r'^-([a-zA-Z0-9])\s+()(?:-\s*)?(.+)$',l)
        if not m:continue
        opt,arg,desc=m.groups()
        if len((arg or '').split())>3:continue
        text,default=split_hint(desc)
        rows.setdefault(opt,((arg or '').strip(),text,default))
    return rows
def lexicon():
    return Counter(text for n in HANDLERS if n not in CORE for k,(arg,text,default) in help_flags(n).items())
if __name__=='__main__':
    stat=lexicon()
    print(len(stat),'unique option glosses',sum(stat.values()),'rows')
    d=[(n, ''.join(sorted(set(v['options'])-set(help_flags(n))))) for n,v in HANDLERS.items() if n not in CORE]
    print('Accepted without help',[(n,l) for n,l in d if l and l!='h'])
    print('Help only',[(n,''.join(sorted(set(help_flags(n))-set(v['options'])))) for n,v in HANDLERS.items() if n not in CORE and v['options'] and set(help_flags(n))-set(v['options'])])
