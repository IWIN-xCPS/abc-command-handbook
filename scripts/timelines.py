"""Small annotated timelines for the exact scripts distributed in abc.rc."""
import re
from sources import ROOT
from sketches import box, text, BLUE, TEAL, INK, MINT, MIST, arrow

PURPOSE = {
    'b': ('Balance', '平衡'), '&b': ('Balance GIA','平衡 GIA'),
    'balance': ('Balance','平衡'), 'rw': ('Rewrite','重写'),
    'rwz': ('Rewrite · allow ties','允许零收益重写'),
    'rs': ('Resubstitute','重代入'), 'rsz': ('Resub · allow ties','允许零收益重代入'),
    'rf': ('Refactor','提取因子'), 'rfz': ('Factor · allow ties','允许零收益分解'),
    'st': ('Hash into AIG','结构哈希'), 'strash': ('Hash into AIG','结构哈希'),
    'drw': ('DAR rewrite','DAR 重写'), 'drf': ('DAR refactor','DAR 分解'),
    'ifraig': ('Prove matches','验证候选等价性'),
    'fraig_store': ('Save a snapshot','保留一份快照'),
    'fraig_restore': ('Merge snapshots','合并快照'),
    'sweep': ('Simplify logic','化简逻辑'), 'sop': ('Convert to SOP','转为与或式'),
    'logic': ('Logic network','转回逻辑网络'),
    'multi': ('Group ANDs','合并与节点'), 'fx': ('Extract factors','提取公因子'),
    '&fx': ('Extract factors','提取公因子'), '&jf': ('Map LUT cuts','映射 LUT 割'),
    'read_init': ('Load initial state','读入初态'),
    'undc': ('Encode unknowns','编码未知初值'), 'zero': ('Zero initial state','零初态化'),
    'w': ('Write AIGER','写出 AIGER'), 'pdr': ('Check safety','验证安全性'),
    '&ps': ('Read GIA stats','读取 GIA 统计'),
    '&gla_derive': ('Derive abstract AIG','生成抽象电路'),
    '&vta_gla': ('Convert abstraction','转换抽象方式'),
    '&get': ('Copy into GIA','复制到 GIA'), '&put': ('Back to ABC','送回普通工作区'),
    'rec_add3': ('Record candidates','记录候选结构'),
    'bidec': ('Decompose','分解逻辑'), 'if': ('Map LUTs','映射到 LUT'),
    'dc2': ('Optimize AIG','优化 AIG'),
}


def scripts(pages):
    rc = (ROOT/'abc.rc').read_text(encoding='utf8')
    aliases = dict(re.findall(r'(?m)^alias\s+(\S+)\s+"([^"\n]+)"', rc))
    result = {}
    for key, item in pages.items():
        if item['group']!='Scripts' or item['tier']=='A':
            continue
        steps = []
        for command in aliases[item['name']].split(';'):
            op = command.split()[0]
            label = PURPOSE.get(op)
            if label is None:
                assert op in aliases, op
                label = ('Run subscript','执行子脚本')
            steps.append((command.strip(), *label))
        result[key] = steps
    return result


def selected(steps):
    return [j for j,step in enumerate(steps) if step[0].split()[0] in
            {'rs','rsz','rwz','rfz','fraig_store','rec_add3','&get','zero','pdr'}]


def strip(steps, lang):
    cols = 4 if len(steps)%4==0 and max(len(s[0]) for s in steps)<=12 else 3
    rows = (len(steps)+cols-1)//cols
    # Distribute partial rows evenly. Numbers preserve order across line breaks.
    cols = (len(steps)+rows-1)//rows
    width = 666//cols
    parts = []
    for j, step in enumerate(steps):
        y = 65*(j//cols)
        x = (j%cols)*width+20
        emphasize = j in selected(steps)
        ink, fill = (TEAL, MINT) if emphasize else (BLUE, MIST)
        parts += [box(x,y+4,width-20,54,fill,fill),
                  text(x+16,y+24,j+1,ink,13),
                  text(x+width//2,y+25,step[0],ink,14,700),
                  text(x+width//2-10,y+46,step[1+lang],INK,14,500)]
        if j%cols!=cols-1 and j+1<len(steps):
            parts.append(arrow(x+width-16,y+30,12))
    return ''.join(parts), rows*65
