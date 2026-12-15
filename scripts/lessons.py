"""Paired examples. Each panel is also used in the static Markdown comparison."""
from itertools import product
from sketches import (BLUE, TEAL, INK, AMBER, MIST, MINT, WARN, WIRE, WHITE,
                      path, box, dot, text, arrow)

# Each panel has a 310 × 158 viewBox. The caption is part of the diagram.
def badge(x, y, word, w=48, color=BLUE, fill=MIST):
    return box(x-w/2, y-15, w, 30, color, fill, 6) + text(x, y+5, word, color, 15)


def result(label, warning=False):
    color, fill = (AMBER, WARN) if warning else (TEAL, MINT)
    return box(8, 123, 294, 30, fill, fill) + text(155, 143, label, color, 15)


def signal(x, y, name):
    return text(x, y+5, name, INK, 15)


def hashing(invert, t):
    svg = text(155, 19, 'a ∧ b   /   a ∧ ¬b' if invert else 'a ∧ b   /   b ∧ a', INK, 16)
    svg += signal(23, 43, 'a') + signal(23, 103, 'b')
    if invert:
        svg += (path('M35 43H127 M35 103H60V57H127 M91 43V89H127 M60 103H127')
                + dot(60,103) + dot(91,43)
                + dot(117,103,AMBER,6) + dot(117,103,WHITE,3.8)
                + badge(151, 50, '∧') + badge(151, 96, '∧')
                + path('M175 50H254 M175 96H254'))
    else:
        svg += (path('M35 43H87V66H127 M35 103H87V80H127 M175 73H214V50H254 M214 73V96H254')
                + badge(151,73,'∧',48,TEAL,MINT) + dot(214,73,TEAL))
    svg += signal(270,50,'y₁') + signal(270,96,'y₂')
    return svg + result(t('Inverted edge · 2 ANDs','反相边 · 两个与节点') if invert else
                        t('One key · 1 AND','同一个键 · 一个与节点'), invert)


def products(a, b, c, d, last='∨', shared=False):
    color, fill = (TEAL,MINT) if shared else (BLUE,MIST)
    svg = path('M44 36H87 M44 54H87 M44 88H87 M44 106H87 M135 45H171V62H206 M135 97H171V80H206 M254 71H284')
    for pin, y in zip((a,b,c,d),(36,54,88,106)):
        svg += signal(28,y,pin)
    return (svg + badge(111,45,'∧',48,color,fill) + badge(111,97,'∧',48,color,fill)
            + badge(230,71,last))


def factor(second, t):
    if not second:
        return (text(155,17,'(a ∧ b) ∨ (a ∧ c)',INK,16) + products('a','b','a','c')
                + result(t('3 AND nodes in the AIG','AIG 中需 3 个与节点')))
    return (text(155,17,'a ∧ (b ∨ c)',INK,16)
            + path('M44 39H175V58H206 M44 83H87 M44 101H87 M135 92H175V76H206 M254 67H284')
            + signal(28,39,'a') + signal(28,83,'b') + signal(28,101,'c')
            + badge(111,92,'∨') + badge(230,67,'∧',48,TEAL,MINT)
            + result(t('2 AND nodes in the AIG','AIG 中需 2 个与节点')))


def substitute(wrong, t):
    # The same input distinguishes the two candidate divisors.
    a,b,c = 1,1,0
    target = (a & b) | (a & c)
    divisor = b & c if wrong else b | c
    return (text(155,18,'a,b,c = 1,1,0      (a∧b) ∨ (a∧c) = 1',INK,15)
            + path('M53 42H169V61H196 M53 77H72 M53 97H72 M120 87H169V79H196 M244 70H262')
            + signal(31,42,'a=1') + signal(31,77,'b=1') + signal(31,97,'c=0')
            + badge(96,87,'∧' if wrong else '∨') + text(145,78,f't={divisor}',BLUE,14)
            + badge(220,70,'∧') + signal(281,70,a & divisor)
            + result(f'a ∧ t = {a & divisor}   ≠   {target}' if wrong else f'a ∧ t = {a & divisor}   =   {target}', a & divisor != target))


def cascade(done, t):
    if not done:
        return (path('M32 22H58 M32 42H58 M106 32H120V54H137 M32 74H137 M185 64H206V82H221 M32 102H221 M269 92H284')
                + ''.join(signal(18,y,k) for y,k in [(22,'a'),(42,'0'),(74,'b'),(102,'c')])
                + badge(82,32,'∧') + text(144,25,'t = 0',BLUE,14)
                + badge(161,64,'∨') + text(217,56,'u',BLUE,15)
                + badge(245,92,'∧') + signal(295,92,'y') + result('t = a ∧ 0 = 0'))
    return (text(155,24,'u = t ∨ b = 0 ∨ b = b',INK,16)
            + path('M81 50H110V62H131 M81 93H110V80H131 M179 71H230')
            + signal(66,50,'b') + signal(66,93,'c') + badge(155,71,'∧',48,TEAL,MINT)
            + signal(245,71,'y') + result('y = b ∧ c'))


def gain(reuse, t):
    # Both versions compute a four-input AND. Only the second can reuse existing nodes.
    return (text(155,17,'(a ∧ c) ∧ (b ∧ d)',INK,16)
            + products('a','c','b','d','∧',reuse)
            + result(t('3 removed − 1 new = 2 saved','删除 3 个，新增 1 个，净省 2 个') if reuse
                     else t('3 removed − 3 new = 0 saved','删除 3 个，新增 3 个，净省 0 个')))


def next_state(safe, en, q, r):
    # The latch-input cubes in examples/flows/{safe,bug}.blif.
    return (en & (1-r), (1-en) & (1-q)) if safe else (en,q)


def unroll(key, second, t):
    safe = key=='dsec' and not second
    bound = 2 if key=='bmc' and not second else 3
    q = r = 0
    equation = 'q′ = en ∧ ¬r,   r′ = ¬en ∧ ¬q' if safe else 'q′ = en,   r′ = q'
    svg = text(155,17,equation,INK,15)
    for j in range(3):
        x = 48+j*107
        if j:
            svg += arrow(x-74,69,40, WIRE if j<bound else '#b5c3cf')
            svg += text(x-53,57,'en=1',WIRE,12)
        if j>=bound:
            svg += text(x,39,'t2',WIRE) + badge(x,69,'?',56,WIRE,'#eff3f6')
            continue
        bad = q & r
        svg += text(x,39,'t'+str(j),BLUE) + badge(x,69,str(q)+str(r),56,AMBER if bad else BLUE,WARN if bad else MIST)
        svg += text(x,106,'bad='+str(bad),AMBER if bad else TEAL,14)
        q,r = next_state(safe,1,q,r)
    if bound<3:
        return svg+result(t('Frame 2 remains unchecked','第 2 帧尚未检查'),True)
    return svg+result(t('Same inputs · bad stays low','相同输入下 bad 保持为 0') if safe
                      else t('First failure at frame 2','第 2 帧首次出错'),not safe)


def mismatch(key, second, t):
    a,b = ((1,0) if second else (1,1) if key=='miter' else (0,0))
    left,right = a & b, a | b
    svg = text(155,18,f'a = {a}, b = {b}',INK,16)
    for y,op,value,mid in [(46,'∧',left,62),(97,'∨',right,80)]:
        svg += signal(26,y-11,a) + signal(26,y+11,b)
        svg += path(f'M39 {y-11}H62 M39 {y+11}H62 M110 {y}H161V{mid}H188')
        svg += badge(86,y,op) + text(135,y-7,str(value),BLUE,15)
    svg += badge(212,71,'⊕') + path('M236 71H265') + text(280,77,str(left^right),AMBER if left!=right else TEAL,18)
    return svg + result(t('Different outputs · witness','输出不同，找到反例') if left!=right else
                        t('This input agrees','这次相同，其他输入呢？'),left!=right)


def tabulate(columns, rows, highlight=(), bad=False):
    svg = ''
    w = 292/len(columns)
    for j,label in enumerate(columns):
        svg += text(round(9+w*(j+.5)),16,label,INK,14)
    for i,row in enumerate(rows):
        y = 34+22*i
        if i in highlight:
            color, bg = (AMBER,WARN) if bad else (TEAL,MINT)
            svg += box(8,y-12,294,21,bg,bg,4)
        else:
            color=INK
        for j,value in enumerate(row):
            svg += text(round(9+w*(j+.5)),y+4,value,color,14)
    return svg


def verify(key, second, t):
    inputs = list(product((0,1), repeat=2))
    if key=='prove':
        rows = []
        for a,b in inputs:
            l,r = a&b,a|b
            rows.append((f'{a} {b}',l,r,l & (1-r) if second else l^r))
        marks = [i for i,r in enumerate(rows) if r[-1]]
        return (tabulate(['a b','L','R','L ∧ ¬R' if second else 'L ⊕ R'],rows,marks,True)
                + result('UNSAT' if not marks else 'SAT · 01, 10',bool(marks)))
    if key=='fraig':
        rows = [(f'{a} {b}',(a&b)|(a & (1-b)),a if second else b) for a,b in inputs]
        marks = [i for i,r in enumerate(rows) if r[1]!=r[2]]
        return (tabulate(['a b','u','a' if second else 'b'],rows,marks,True)
                + result('u ≡ a' if second else 'u ≠ b   ·   01, 10',not second))
    rows = []
    for b,c in inputs:
        a=1
        rows.append((f'{a}{b}{c}',a & (b|c), (a&b)|(a&c) if second else a&b))
    marks = [i for i,r in enumerate(rows) if r[1]!=r[2]]
    return (tabulate(['abc','a∧(b∨c)','ab ∨ ac' if second else 'a∧b'],rows,marks,True)
            + result('UNSAT · u ≡ ab ∨ ac' if second else 'SAT · 101', not second))


def substitute_mux(sel, t):
    s = int(not sel)
    x = '1' if s else '–'
    y = '–' if s else '1'
    svg = ''.join(text(px,18,pin,INK,14) + text(px,39,value,TEAL,16)
                  for px,pin,value in zip((55,119,183,247),('sel','left','right','mux'),(s,x,y,1)))
    svg += path('M84 69H144M84 99H144M198 84H251')
    svg += path('M144 55L198 69V99L144 113Z',BLUE,MIST)
    svg += text(168,89,'MUX',INK,14)
    svg += text(50,74,'left',INK) + text(50,104,'right',INK) + signal(265,84,1)
    return svg+path(f'M84 {69 if s else 99}H144',TEAL,width=4)+result('mux = left' if s else 'mux = right')


def clauses(second, t):
    a,b,y = 1,int(not second),1
    vals = [y | (1-a) | (1-b),(1-y)|a,(1-y)|b,y]
    rows = list(zip(['y ∨ ¬a ∨ ¬b','¬y ∨ a','¬y ∨ b','y'], vals))
    return (tabulate([t('Clause','子句'),f'y=1, a={a}, b={b}'],rows,[2] if second else [],True)
            + result(t('Clause 3 fails','第 3 条子句不成立') if second else t('All four shown hold','图中四条子句均成立'), second))



def balance(branch, t):
    if branch:
        return (text(155,17,'(a ∧ b) ∧ (c ∧ d)',INK,16) + products('a','b','c','d','∧',True)
                + result(t('3 ANDs · 2 levels','3 个与门 · 2 层')))
    return (text(155,17,'((a ∧ b) ∧ c) ∧ d',INK,16)
            + ''.join(signal(17,y,l) for y,l in zip((30,50,78,108),'abcd'))
            + path('M30 30H51 M30 50H51 M99 40H117V58H135 M30 78H135 M183 68H201V88H219 M30 108H219 M267 98H290')
            + badge(75,40,'∧') + badge(159,68,'∧') + badge(243,98,'∧')
            + result(t('3 ANDs · 3 levels','3 个与门 · 3 层')))


def verilog(which, t):
    value=0x9696
    svg = text(155,19,"16'h9696",INK,16)
    for i in range(16):
        x=290-18*i
        svg += text(x,48,i,WIRE,12)
        if i==which:
            svg += box(x-9,55,18,26,TEAL,MINT,4)
        svg += text(x,73,(value>>i)&1,TEAL if i==which else INK,15)
    x=290-18*int(which)
    svg += path(f'M{x} 108V86m-5 5 5 -5 5 5',TEAL)
    svg += text(148,105,f'in = {int(which):04b}',BLUE,16)
    return svg+result(f'TT[{int(which)}] = {(value>>which)&1}')


def levels(by_index, t):
    data = [('match',7),('mux',5),('parity',4)]
    svg=''
    for j,(i,(name,d)) in enumerate(enumerate(data) if by_index else sorted(enumerate(data),key=lambda it:it[1][1])):
        y=22+j*35
        svg += text(43,y+4,name,INK,14)
        for n in range(d):
            svg += box(86+n*22,y-9,16,18,BLUE if by_index or d>5 else TEAL,MIST if by_index or d>5 else MINT,3)
        svg += text(267,y+4,f'{i}={d}' if by_index else f'{100*(j+1)/3:.1f}%',INK,14)
    return svg+result(t('Output index = depth','输出编号 = 层数') if by_index else t('By level 5 → 2 of 3','截至第 5 层 → 3 个中有 2 个'))


def mapping(two, t):
    if two:
        return (path('M36 26H66 M36 46H66 M142 36H165V56H185 M36 78H185 M261 67H286')
                + badge(104,36,'AND2',76)+badge(223,67,'AND2',76)
                + ''.join(signal(20,y,n) for y,n in zip((26,46,78),'abc'))
                + text(155,109,'(a ∧ b) ∧ c',INK,16)
                + result(t('Two cells · 2 levels','两个单元 · 两层逻辑')))
    return (path('M68 27H120 M68 49H120 M68 71H120 M196 49H247')
            + box(120,15,76,68,TEAL,MINT) + text(158,54,'AND3',TEAL,15)
            + ''.join(signal(50,y,n) for y,n in zip((27,49,71),'abc'))
            + text(155,109,'a ∧ b ∧ c',INK,16)
            + result(t('One possible 3-input match','一种可行的三输入匹配')))


def depth(key, after, t):
    # Recorded pilot values. Depth has a common scale of seven in both panels.
    metrics = {
        'gia-ps': ((22,7,'AND'),(7,3,'LUT')),
        'gia-get': ((14,7,'nd'),(20,7,'AND')),
        'gia-put': ((20,5,'AND'),(7,3,'LUT')),
        'gia-dc2': ((20,7,'AND'),(20,4,'AND')),
        'print_stats': ((14,7,'nd'),(20,7,'AND')),
    }
    n,lev,unit=metrics[key][after]
    svg=text(52,35,'lev',INK,15)
    for j in range(7):
        svg+=box(94+j*28,17,22,26,BLUE if j<lev else '#dce6f2',MIST if j<lev else WHITE,4)
        if j<lev:
            svg+=text(105+j*28,35,j+1,BLUE,14)
    if key in ('gia-ps','gia-get','gia-put','print_stats'):
        label = t('SOP nodes','SOP 节点') if unit=='nd' else unit
        svg+=text(155,91,f'{label} × {n}',TEAL,19)
    else:
        svg+=text(52,86,unit,INK,15)
        for j in range(20):
            svg+=box(92+j*10,69,6,26,TEAL if j<n else '#dce6f2',MINT if j<n else WHITE,2)
    return svg+result(f'{unit} = {n} · lev = {lev}')


def metrics(key,t):
    return {
        'gia-ps':(t('Why are there two depths after &if -K 4?', '为什么 &if -K 4 之后会有两个深度？'),
            t('On pilot, &ps reports the AND graph first. The Mapping line measures the LUTs that cover it. One LUT can span several AND levels.',
              '在 pilot 上，&ps 先报告与节点构成的图。Mapping 行按覆盖这张图的 LUT 计数。一个 LUT 可以跨越多层与节点。')),
        'gia-get':(t('Did &get replace the original network?', '&get 替换了原来的网络吗？'),
            t('Both reports describe pilot after one &get. The original network keeps its SOP nodes. The copy in GIA uses two-input ANDs and edge inversions.',
              '两份报告都取自同一次 &get 之后的 pilot。原网络保留 SOP 节点，GIA 副本则采用二输入与节点和反相边。')),
        'gia-put':(t('What does &put bring back?', '&put 带回了什么？'),
            t('Two separate pilot runs start from the same AIG. &b leaves an AND graph. &if supplies a LUT cover that &put can rebuild as logic nodes.',
              '两次运行从同一个 pilot AIG 出发。&b 保留与节点构成的图，&if 提供 LUT 覆盖，&put 可以按覆盖重建逻辑节点。')),
        'gia-dc2':(t('What changed if the AND count stayed at 20?', '与节点一直是 20 个，哪里变了？'),
            t('On pilot, the DAR passes regroup ANDs and replace local cones before returning the graph to GIA. The longest dependency chain shrinks by three levels.',
              '在 pilot 上，DAR 重新组织与节点并替换局部逻辑锥，再转回 GIA。最长依赖链缩短了三层。')),
        'print_stats':(t('Why did 14 nodes turn into 20?', '为什么 14 个节点变成了 20 个？'),
            t('In pilot, one SOP node can contain several product terms. After strash, each counted AND has exactly two inputs. Compare depth separately.',
              '在 pilot 中，一个 SOP 节点可以包含多个乘积项。strash 后每个与节点只有两个输入。深度需要单独比较。')),
    }.get(key)


def worked(key, zh):
    def t(en, cn):
        return cn if zh else en
    examples = {
        'strash': (hashing, t('When can two outputs share an AND?', '两个输出何时能共享一个与节点？'),
                   t('ABC orders the two inputs before lookup. A dot joins wires. The open circle inverts b, so that pair has a different key.',
                     'ABC 先把输入对排序，再查找已有节点。实心点表示连线相接。空心圈表示对 b 取反，反相后的输入对有不同的键。')),
        'refactor': (factor,t('What does factoring out a save?', '提取公因子 a 能节省什么？'),
                     t('Each ∧ costs one AND. The ∨ also costs one AND through inverted edges. The saving assumes both old products can be removed.',
                       '∧ 需要一个与节点。借助反相边，∨ 也只需一个与节点。这里假设旧的两个乘积项都可以删除。')),
        'resub': (substitute,t('Which existing signal t can replace part of the circuit?', '哪条已有信号 t 可以复用？'),
                  t('Try y = a ∧ t. One mismatch rejects a divisor. A replacement must agree for every relevant input.',
                    '尝试用 y = a ∧ t 替代原函数。一次不符就能淘汰候选，替代式必须在所有相关输入下都成立。')),
        'sweep': (cascade,t('How far does a single zero propagate?', '一个常量 0 能简化多少逻辑？'),
                  t('The first AND forces t low. Replacing t by 0 turns the OR into a wire from b to the final AND.',
                    '第一个与门使 t 恒为 0。代入后，或门化成了从 b 到末级与门的一条连线。')),
        'drw': (gain,t('How does reuse change the cost of a rewrite?', '复用节点怎样改变重写收益？'),
                t('Replace (a∧b)∧(c∧d). Assume all three old ANDs can go. Blue gates cost a new node. Green gates already exist elsewhere.',
                  '替换 (a∧b)∧(c∧d)，假设原来三个与节点都能删除。蓝色门需要新增节点，绿色门表示能复用已有节点。')),
        'read_blif': (substitute_mux,t('Which data pin does a BLIF cube select?', 'BLIF 的一行立方选中了哪个数据输入？'),
                      t('The first bit selects a branch. A dash lets that input take either value. Each row shown makes mux high.',
                        '第一位选择分支。短横线表示这一位可以取任意值。图中的两行都让 mux 输出 1。')),
        'write_cnf': (clauses,t('Can this input satisfy the asserted AND?', '这组输入能满足要求输出为 1 的与门吗？'),
                      t('The first three clauses encode y = a ∧ b. A unit clause requires y = 1. The separate constant clause −5 is omitted here.',
                        '前三条子句编码 y = a ∧ b，单子句要求 y = 1。图中略去单独约束常量的子句 −5。')),
    }
    examples.update({
        'gia-b': (balance,t('How can three ANDs take only two levels?', '三个与门为什么只需两层？'),
                  t('The inputs arrive together. On the right, a∧b and c∧d can start at the same time. This grouping preserves the four-input AND.',
                    '四个输入同时到达。平衡树中的 a∧b 与 c∧d 可以并行计算，最终仍是同一个四输入与函数。')),
        'write_verilog': (verilog,t('Which bit drives the LUT output?', 'LUT 的输出取自哪一位？'),
                          t('In the exported LUT, assign out = TT[in] treats the input as an address. Bit 0 is the rightmost bit of the hexadecimal constant.',
                            '导出的 LUT 用 assign out = TT[in] 将输入作为地址。第 0 位在十六进制常量的最右端。')),
        'print_level': (levels,t('Does 66.7% mean two outputs end at level 5?', '66.7% 表示有两个输出都在第 5 层吗？'),
                        t('After strash on pilot, the percentage adds up all outputs at or below the given level. The -o listing follows the original port order.',
                          '对 pilot 执行 strash 后，百分比统计截至该层已经完成的所有输出。-o 按原始端口次序逐项列出。')),
        'gia-nf': (mapping,t('Which matches disappear when the cut gets smaller?', '缩小割之后，哪些匹配会消失？'),
                   t('In teaching.genlib, AND3 can cover all three inputs at once. A two-leaf limit rules it out. The panels show one cone. The pilot example below counts the entire design.',
                     '教学库中的 AND3 可一次覆盖三个输入。限制为两个叶节点后，这种匹配会被排除。图中展示一个局部逻辑锥，下文的 pilot 示例统计整个电路。')),
    })
    metric = metrics(key,t)
    if metric:
        title, note = metric
        fn = lambda n,t: depth(key,n,t)
    elif key in ('bmc','dsec'):
        title = t('What changes when the bound grows?', '多查一帧会发现什么？') if key=='bmc' else t('When do two machines disagree?', '两个状态机在哪一帧出现差异？')
        note = t('Each box shows qr. Both registers start at 0. A prime marks the next state. Drive en high on both edges and check bad = q ∧ r at each frame.',
                 '框内按顺序写出 q 和 r，初值均为 0，撇号表示下一拍的值。连续两拍输入 en = 1，逐帧检查 bad = q ∧ r。')
        fn = lambda n,t: unroll(key,n,t)
    elif key in ('miter','gia-cec'):
        title = t('Which input makes the miter high?', '哪组输入能让比较电路输出 1？')
        note = t('The AND and OR see the same inputs. XOR (⊕) flags a difference. A single 1 disproves equivalence.',
                 '与门和或门接收同一组输入。两者输出不同时，异或门（⊕）输出 1。找到一次这样的差异即可否定等价。')
        fn = lambda n,t: mismatch(key,n,t)
    elif key in ('prove','fraig','ifraig'):
        title, note = {
            'prove': (t('Which query has a satisfying input?', '哪种查询存在满足赋值？'),
                      t('Let L = a ∧ b and R = a ∨ b. Look for a 1 in the last column. Testing L ⇒ R means looking for L ∧ ¬R.',
                        '设 L = a ∧ b，R = a ∨ b。在最后一列中寻找 1。要证明 L ⇒ R，就搜索违反蕴含的情况 L ∧ ¬R。')),
            'fraig': (t('Which node can share a representative with u?', '哪个节点和 u 可以共用一个代表？'),
                      t('For u = (a∧b) ∨ (a∧¬b), compare its column with b and then a. Simulation suggests pairs. SAT checks all remaining possibilities.',
                        '设 u = (a∧b) ∨ (a∧¬b)。先与 b 比，再与 a 比。仿真筛选候选对，SAT 检查是否还存在让两者不同的赋值。')),
            'ifraig': (t('How does one counterexample split a candidate class?', '一个反例怎样拆分候选等价类？'),
                       t('With a = 0 all three functions are 0. Here a = 1. Juxtaposition means AND. Only ab differs from u = a∧(b∨c).',
                         'a = 0 时三个函数都为 0。表中 a = 1，字母相邻表示与运算。只有 ab 会与 u = a∧(b∨c) 不同。')),
        }[key]
        fn = lambda n,t: verify(key,n,t)
    elif key in examples:
        fn, title, note = examples[key]
    else:
        return None
    return [title, note, fn(False,t), fn(True,t)]
