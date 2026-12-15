"""Build the pilot ABC revision. python build_mingw.py ABC_ROOT OUTPUT_EXE"""
from pathlib import Path
import os,sys,subprocess,re,concurrent.futures
# MinGW64 gcc and g++ must be on PATH. Use a fresh source tree.
import tempfile
src=Path(sys.argv[1]).resolve()
target=Path(sys.argv[2]).resolve()
if target.exists():sys.exit('Choose an unused executable path')
os.chdir(src)
scratch=tempfile.TemporaryDirectory()

m=Path("Makefile").read_text()
mods=re.findall(r'src/[\w/]+',m[m.index('MODULES :='):m.index('\nall:')]+m[m.index('  MODULES +='):m.index('  $(call abc_info,$(MSG_PREFIX)Compiling with CUDD)')])
sources=[]
for mod in mods:
    if mod=='src/ext':continue
    s=Path(mod,'module.make').read_text()
    s=re.sub('#[^\n]*','',s)
    sources+=re.findall(r'src/[\w./-]+\.(?:cpp|cc|c)\b',s)
sources=list(dict.fromkeys(sources))
print(len(sources),[p for p in sources if not Path(p).exists()],flush=True)
dest=Path(scratch.name)
def obj(p):return dest/(p.replace('/','_')+'.o')
def compile_source(p):
    o=obj(p)
    if o.exists():return 0
    flags=['-c','-Isrc','-DABC_USE_STDINT_H=1','-DWIN32_NO_DLL','-DABC_USE_CUDD=1','-DABC_USE_PTHREADS','-w','-O0','-Wa,-mbig-obj']
    if 'cadical/' in p: flags+=['-DWIN32']
    if p.endswith(('sswPart.c','utilPth.c')):flags+=['-include','windows.h']
    cmd=(['gcc','-std=gnu11','-fpermissive'] if p.endswith('.c') else ['g++','-std=c++17','-fpermissive','-fno-exceptions'])+flags+[p,'-o',str(o)]
    r=subprocess.run(cmd,capture_output=True)
    if r.returncode:
        print(p,r.stderr.decode(errors='replace')[:600],flush=True)
    return r.returncode
with concurrent.futures.ThreadPoolExecutor(10) as t:
    n=0
    for i,v in enumerate(t.map(compile_source,sources)):
        n+=bool(v)
        if i%200==0:print(i,'compiled, errors',n,flush=True)
if n:sys.exit(1)
rsp=dest/'objects.txt'
rsp.write_text('\n'.join('"'+obj(p).as_posix()+'"' for p in sources))
sys.exit(subprocess.run(['g++','@'+str(rsp),'-static','-lpthread','-lws2_32','-lpsapi','-lshlwapi','-Wl,--stack,67108864','-o',str(target)]).returncode)
