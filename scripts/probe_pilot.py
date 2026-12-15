"""Save a restricted set of help transcripts, with no design loaded."""
from catalog import invoke, PILOT, ROOT, write_json
from pathlib import Path
from tempfile import TemporaryDirectory
import sys,shutil,re
src,exe=[Path(v).resolve() for v in sys.argv[1:]]
records={}
with TemporaryDirectory() as wd:
    shutil.copyfile(src/'abc.rc',Path(wd)/'abc.rc')
    for name in PILOT:
        request='alias resyn2' if name=='resyn2' else name+(' -?' if name=='&if' else ' -h')
        s=invoke(exe,wd,'source abc.rc; '+request)
        assert 'usage:' in s.lower() or (name=='resyn2' and 'rwz' in s),(name,s)
        records[name]={'query':request,'response':s.strip()}
    # A nonzero option parser result does not imply a nonzero process exit code.
    for request in ['if -M 1','read -b -h']:
        s=invoke(exe,wd,request)
        assert 'usage:' in s.lower()
        records[request]={'query':request,'response':s.strip()}
    Path(wd,'examples').mkdir()
    shutil.copyfile(ROOT/'examples/pilot.blif',Path(wd,'examples/pilot.blif'))
    request='read examples/pilot.blif; strash; &get; &if -h; &ps'
    s=invoke(exe,wd,request)
    print(s.strip())
    assert 'usage:' not in s.lower() and 'Mapping (K=' in s
    records['&if -h']={'query':request,'response':s.strip()}
write_json(ROOT/'data/evidence/pilot-help.json',records)
