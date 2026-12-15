"""Capture usage only when the local parser has a known route to its usage label."""
import re, argparse, json, subprocess, tempfile, shutil
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from sources import ROOT, PIN, write_json, extract

def request(name,body,entry):
    if name=='%ufar':return '%read examples/flows/and.v; %ufar -h'
    if name=='espresso':return 'espresso -h'
    # ABC's -h is not universally help. Never dispatch an unreviewed wrapper or shell command.
    extra="""&if3 &if4 &nf3 &nf4 &solver &solver2 @aig_cost @partition @stitch
    agr capo casexact history lutcasdec2 lutexact2 mvsis pa_rf pa_rs pa_rw
    pdr2 runeco2 satoko sis twoexact2 undo""".split()
    if name in extra:
        return name+' -h'
    if not entry['options'] or not entry['usage'] or name=='l2ssim':
        return ''
    pre=body.split('Extra_UtilGetopt')[0]
    if re.search(r'system\s*\(|fopen\s*\(|_popen|remove\s*\(|unlink\s*\(|rename\s*\(|_Exec\w*\s*\(',pre):return ''
    branch=entry['cases'].get('h')
    if 'h' in entry['options'] and not branch and re.search(r'(?:else|EOF\s*\))\s*goto\s+usage\s*;',body):
        return name+' -h'
    if branch and (branch['help'] or re.search(r"case\s*'h'\s*:\s*default\s*:\s*goto\s+usage\s*;",body)):
        return name+' -h'
    if re.search(r'default\s*:\s*goto\s+usage\s*;',body):
        return name+(' -h' if 'h' in entry['options'] and not branch else ' -?')
    return ''

def collect(src,exe):
    entries,bodies=extract(src,True)
    assert entries==json.loads((ROOT/'data/evidence/handlers.json').read_text(encoding='utf8'))
    def one(name):
        q=request(name,bodies[name][0],entries['handlers'][name])
        if not q:return None
        with tempfile.TemporaryDirectory() as wd:
            if name=='%ufar':
                folder=Path(wd)/'examples/flows'
                folder.mkdir(parents=True)
                shutil.copyfile(ROOT/'examples/flows/and.v',folder/'and.v')
            r=subprocess.run([str(exe),'-s','-c',q],cwd=wd,capture_output=True,timeout=12)
            s=(r.stdout+r.stderr).decode('utf8').replace('\r','')
            # The source literal already contains U+FFFD in this conference citation.
            if name=='&force':s=s.replace('GLSVLSI\ufffd03','GLSVLSI 03')
            if name=='&odc':
                # A mismatched format specifier prints a varying integer instead of a yes/no flag.
                s,num=re.subn(r'(?m)(-v\s+:\s+toggles printing verbose information \[default = )-?\d+\]',r'\1omitted]',s)
                assert num==1
            s=re.sub(r'\x1b\[[0-9;]*m','',s)
            s=re.sub(r'^=+ ABC command line [^\n]*\n','',s).strip()
            s=re.sub(r'[\w.+-]+@[\w.-]+\.\w+', '[contact omitted]', s)
            if r.returncode or 'usage' not in s.lower() or re.search(r'(?i)(?:[a-z]:\\Users\\|/home/|(?<![\w.])/Users/)',s):
                print('No usage saved for',name,flush=True)
                return None
            return (name,dict(query=q,response=s))
    with ThreadPoolExecutor(max_workers=3) as pool:
        return dict(k for k in pool.map(one,bodies.keys()) if k)

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('source',type=Path)
    p.add_argument('exe',type=Path)
    p.add_argument('--output',type=Path,default=ROOT/'data/evidence/usage.json')
    args=p.parse_args()
    runs=collect(args.source.resolve(),args.exe.resolve())
    write_json(args.output,runs)
    extended={}
    for name in ['&eslim2','elslim2','&scorr2']:
        with tempfile.TemporaryDirectory() as wd:
            result=subprocess.run([str(args.exe.resolve()),'-s','-c',name+' -/'],cwd=wd,capture_output=True,timeout=12,check=True)
            extended[name]=(result.stdout+result.stderr).decode('utf8','replace').replace('\r','').strip()
            assert 'usage:' in extended[name]
    write_json(args.output.parent/'advanced.json',extended)
    print(len(runs),'usage responses')
