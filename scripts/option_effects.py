"""Overrides for the pinned ABC where an option's spelling hides its behavior."""
import csv
import re
from sources import ROOT

with (ROOT/'data/reference/option-effects.csv').open(encoding='utf8') as stream:
    EFFECTS = {(row['command'],row['flag']):(row['variable'],row['behavior'])
               for row in csv.DictReader(stream)}

# These variables are local to one handler. The option is parsed but never
# consumed by an operation. Shared state and unreachable cases are kept apart.
UNUSED = {key:var for key,(var,kind) in EFFECTS.items() if kind=='unused'}
MESSAGES = {
    'fVerbose': ('不改变输出的详细程度。','Does not change the level of detail in the output.'),
    'fVeryVerbose': ('不会增加诊断信息。','Does not add diagnostic output.'),
    'fUpdateLevel': ('不能用它控制层级更新。','Does not control level updates.'),
    'fDualOut': ('不会启用双输出模式。','Does not enable dual-output mode.'),
    'fMinCut': ('不能用它选择最小割。','Does not select a minimum cut.'),
    'fIncrem': ('不会启用增量求解。要逐个检查输出，请用 `-s`。','Does not enable incremental solving. Use `-s` to check each output separately.'),
    'opts.conf_limit': ('不能限制求解器的冲突次数。','Does not limit the number of solver conflicts.'),
    'fReverse': ('不会反转真值表位序。需要逆序时请在导出后处理。','Leaves the truth table in its original bit order. Reverse the bits after export if needed.'),
    'fReorder': ('不能用它控制 BDD 变量重排。','Does not control BDD variable reordering.'),
    'fComb': ('不会改变组合逻辑处理方式。','Does not change how combinational logic is handled.'),
    'fZddAlgo': ('不会选择 ZDD 算法。','Does not select the ZDD algorithm.'),
    'fSelected': ('不会改变统计范围。','Does not change which entries are reported.'),
    'fShort': ('不会缩短统计输出。','Does not shorten the report.'),
    'fNewAlgo': ('不会切换算法。','Does not switch algorithms.'),
    'fNewOrder': ('不会改变处理顺序。','Does not change the processing order.'),
    'fShowMulti': ('不会额外列出乘法器。','Does not list multipliers.'),
    'fShowAdder': ('不会额外列出加法器。','Does not list adders.'),
    'fDistrib': ('不会打印分布统计。','Does not print distribution statistics.'),
    'fMulti': ('不会改变合并行为。','Does not change merging.'),
    'fSwitch': ('不改变测试行为。','Does not change the test.'),
}
OVERRIDES = {
    ('sop','d'): ('选用正极性。与 `-n` 同用时，最后指定的模式生效。','Select positive polarity. The last of `-d` and `-n` wins.'),
    ('sop','n'): ('选用负极性。重复指定仍为负极性。','Select negative polarity. Repeating the flag keeps this mode.'),
    ('sleep','h'): ('显示用法并返回。','Show usage and return.'),
}

def correction(name,flag,language):
    key=name,flag
    if key in UNUSED:
        var=UNUSED[key]
        if var in ('-', 'opts.verbose'):
            var='fVerbose'
        return ('**不生效**。','**No effect.** ')[language=='en']+MESSAGES[var][language=='en']
    if key in OVERRIDES:
        return OVERRIDES[key][language=='en']

def verify_effects(handlers,bodies=None,src=None):
    for (name,flag),(var,kind) in EFFECTS.items():
        info=handlers[name]
        assert flag in info['cases'] and kind in ('unavailable','shared','unused'),(name,flag)
        assert (flag not in info['options']) == (kind=='unavailable'),(name,flag)
        if not bodies:continue
        body=bodies[name][0].split('\nusage:')[0]
        code=re.sub(r'"(?:\\.|[^"\\])*"','',body)
        if kind=='shared':
            assert var=='glo_fMapped' and name in ('read_verilog','write_hie')
            consumer=(src/'src/base/ver/verCore.c').read_text(encoding='latin1')
            assert re.search(r'p->fMapped\s*=\s*glo_fMapped;',consumer)
        elif var=='-':
            assert re.search(r"case\s*'v'\s*:\s*break;",code)
        elif name=='&sat3':
            assert 'Gia_ManSat3Call( pAbc->pGia, fSplit );' in body
            assert not re.search(r'\b(?:opts|fIncrem)\b',body.split('if ( pAbc->pGia == NULL )')[-1])
        else:
            hits=re.findall(r'\b'+re.escape(var)+r'\b',code)
            assert len(hits)==2 and re.search(r'\bint\b[^;{}]*\b'+var+r'\s*=',code),(name,flag,var,hits)
            assert re.search(r"case\s*'"+flag+r"'\s*:\s*"+var+r'\s*\^=\s*1\s*;',code),(name,flag)
