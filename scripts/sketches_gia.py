"""Small combinational and sequential examples for the ABC9 guides."""


def extras():
    from sketches import (AMBER, BLUE, INK, MINT, MIST, TEAL, WARN, WHITE, WIRE,
                          arrow, bits, box, cell, circuit, columns, dot, gate, pair,
                          path, table, text, tile, trio)

    def levels(n):
        return (path('M10 63h144')
                + ''.join(box(16+i*19, 55-i*6, 14, 8+i*6, TEAL if i < n else WIRE,
                              MINT if i < n else WHITE, 2) for i in range(7))
                + text(46, 20, f'lev = {n}', TEAL))

    def parallel(a, b, shared=True):
        wires = (path('M12 40h15V20H144M27 40V60H144') + dot(27, 40)
                 if shared else path('M12 20H144M12 60H144'))
        return wires + cell(83, 20, a, 76) + cell(83, 60, b, 76, TEAL, MINT)

    def graph_alternatives():
        return (path('M16 40H25V20H118M25 40V60H118')
                + cell(82, 20, 'f₁', 44) + cell(82, 60, 'f₂', 44, TEAL, MINT)
                + text(82, 45, '≡', INK, 14))

    def transition(src, dst, label):
        return (cell(27, 40, src, 40) + arrow(50, 40, 63)
                + cell(137, 40, dst, 40, TEAL, MINT) + text(82, 26, label))

    def links(a, b):
        return (path('M9 40H153') + cell(45, 40, a, 55)
                + cell(119, 40, b, 55, TEAL, MINT))

    def xmark(x, y):
        return path(f'M{x-8} {y-8}l16 16m0 -16l-16 16', AMBER, width=3)

    def cross(crossed):
        wire = 'M38 20L126 60M38 60L126 20' if crossed else 'M38 20H126M38 60H126'
        return (path(wire, TEAL, width=2.5)
                + ''.join(cell(x, y, a, 28) for x in (22, 142)
                          for y, a in [(20, 'a' if x == 22 or not crossed else 'b'),
                                       (60, 'b' if x == 22 or not crossed else 'a')]))

    def grid():
        return (''.join(path(f'M{x} 10V70', WIRE, width=1) for x in range(22, 143, 30))
                + ''.join(path(f'M22 {y}H142', WIRE, width=1) for y in range(10, 71, 30))
                + path('M22 40h30V10h60v30h30', TEAL, width=3)
                + ''.join(dot(x, y, TEAL, 5) for x,y in [(22,40),(52,10),(112,40),(142,40)]))

    tree = [(18, 9), (18, 29), (18, 51), (18, 71), (75, 20), (75, 60), (139, 40)]
    edge = '04 14 25 35 46 56'
    boundary = path('M43 7V73M116 7V73', AMBER, width=2.4)
    ff = (box(57, 14, 52, 52, BLUE, WHITE) + path('M57 53l8 5 -8 5', BLUE)
          + text(69, 44, 'D') + text(96, 44, 'Q', TEAL))
    scenes = {
        'balance': (circuit([(10,7),(10,23),(39,39),(68,55),(34,15),(63,26),(92,39)],
                            '04 14 45 25 56 36', mark=(6,))
                    + path('M53 65H91l-5 -5m5 5 -5 5', TEAL, width=2.2)
                    + circuit([(106,8),(106,25),(106,54),(106,71),(129,17),(129,63),(155,40)],
                              edge, mark=(4,5,6))),
        'adds': circuit(tree, edge, '    +++', (6,)),
        'addpair': pair('A+B', 'X+Y', '?'),
        'afterff': links('ƒ', 'D Q'),
        'beforeff': links('D Q', 'ƒ'),
        'abc14': table('ABC', 'nd = 14', active=1),
        'absorb': table('LUT → LUT₁', 'LUT → LUT₂', active=-1),
        'alternative': parallel('a ∧ b', '¬(¬a ∨ ¬b)'),
        'andor': table('x = (1, 0)', 'AND = 0', 'OR = 1', active=2),
        'area': (box(20, 16, 70, 48) + box(74, 16, 70, 48, TEAL, MINT)
                 + box(74, 16, 16, 48, TEAL, TEAL, 2)),
        'automaton': transition('q₀', 'q₁', 'a'),
        'backward': (circuit(tree, edge, mark=(4,6))
                     + path('M115 9H41l7 -6m-7 6 7 6', TEAL, width=2.3)),
        'bad': cell(82, 40, 'bad = 1', 83, AMBER, WARN),
        'boundary': circuit(tree, edge, mark=(4,5)) + boundary,
        'cases': parallel('x = 0', 'x = 1'),
        'choices': graph_alternatives(),
        'clone': parallel('ƒ', 'ƒ'),
        'cofactors': parallel('f(0, y)', 'f(1, y)'),
        'common': (circuit([(20,15),(20,65),(74,40),(141,17),(141,63)],
                           '02 12 23 24', '  ⊕', (2,))),
        'compare_ab': gate('>', 'a', 'b', 'y'),
        'compose': links('ƒ', 'g'),
        'core': table('x', '¬x', 'UNSAT', active=2),
        'cross': (box(8,8,47,64) + box(109,8,47,64,TEAL,MINT)
                  + path('M31 22L132 58M31 58L132 22',TEAL)
                  + ''.join(dot(x,y,TEAL,6) for x in (31,132) for y in (22,58))),
        'cubes': table('x·z ⊕ ¬x·z', 'z', active=1),
        'cuts': circuit(tree,edge) + path('M50 8V72',BLUE,width=2.5) + path('M111 8V72',TEAL,width=2.5),
        'd4': levels(4), 'd5': levels(5), 'd7': levels(7),
        'dataq': parallel('D', 'Q', False),
        'dataset': table('x₁  x₂   y', '0    0    0', '1    1    1', active=2),
        'decision': circuit([(82,15),(46,47),(118,47),(12,69),(68,69),(96,69),(152,69)],
                            '01 02 13 14 25 26', 'xyz', (1,)),
        'diff': bits('0101',(3,),21)+bits('0100',(3,),58),
        'direct': links('LUT', 'LUT') + path('M73 40H90',TEAL,width=4),
        'dq': parallel('Q → CI', 'CO → D', False),
        'dualfile': table('A.aig','B.aig',active=-1),
        'empty': cell(82,40,'∅',48, WIRE,WHITE),
        'enable': table('EN = 1  →  D', 'EN = 0  →  Q', active=1),
        'endpoints': table('PI → FF','FF → FF','FF → PO',active=1),
        'factored': table('ab + ac', 'a(b + c)', active=1),
        'fault': parallel('ƒ(x)', 'ƒ(x)|a=0'),
        'fewer': (cell(33,40,'LUT',44) + cell(82,40,'LUT',44,TEAL,MINT)
                  + box(109,28,44,24,AMBER,WARN) + xmark(131,40)),
        'fewerpins': (path('M22 16H80M22 32H80M22 48H80M22 64H80M132 40H154')
                      + box(80,7,52,65,TEAL,MINT) + text(106,45,'ƒ',TEAL,18) + xmark(38,32)),
        'fixed': table('x = 0    y = a', 'x = 1    y = a',active=-1),
        'gia20': table('GIA', 'and = 20',active=1),
        'grid': grid(),
        'hex': table('0011₂','0x3',active=1),
        'hierarchy': (box(14,7,136,66,BLUE,WHITE)
                      + box(24,17,116,46,BLUE,MIST) + cell(82,40,'ƒ',56,TEAL,MINT)),
        'identity': transition('x','x','g ∘ f'),
        'initone': cell(82,40,'Q₀ = 1',80),
        'initzero': cell(82,40,'Q₀ = 0',80,TEAL,MINT),
        'inverse': parallel('ƒ', 'g', False),
        'invertpins': table('a, b → y', '¬b, a → ¬y',active=1),
        'invff': ff + path('M12 40H57M109 40H152')
                 + ''.join(dot(x,40,TEAL,5)+dot(x,40,WHITE,3) for x in (49,117)),
        'itp': table('A ⇒ I', 'I ∧ B = 0', active=1),
        'khot': bits('10100',(0,2),26)+text(82,66,'K = 2',TEAL),
        'lutpair': links('LUT','LUT'),
        'mask': parallel('y', 'C', False),
        'maskand': gate('&', 'y', 'C', 'z'),
        'matrix': bits('1010',(0,2),22) + bits('0110',(1,2),57),
        'monotone': table('f(0, y) ≤ f(1, y)', '0 → 1   ✓', active=0),
        'mult': gate('×','A','B','P'),
        'named': table('GIA','a, b → y',active=1),
        'neuron': tile('Σ + b'),
        'newinit': table('Q₀  Q₁  …  Qₙ', 'Q₀ ← Qₙ',active=1),
        'npn': table('f(x, y)', '¬f(¬y, x)', active=1),
        'odc': table('f₀ = f₁', 'ODC = 1',active=1),
        'onehot': bits('0100',(1,),22)+bits('0001',(3,),57),
        'options': parallel('A', 'B'),
        'order': cross(False), 'shuffle': cross(True),
        'orderedab': table('A₀  A₁   B₀  B₁','LSB → MSB',active=0),
        'outputs': (path('M14 40H49M95 40H119V13H148M119 40H148M119 40V67H148')
                    + cell(72,40,'ƒ',46) + ''.join(dot(148,y,TEAL) for y in (13,40,67))),
        'packlut': box(9,9,146,62,TEAL,WHITE)+cell(50,40,'LUT',52)+cell(114,40,'LUT',52),
        'paircells': links('U₁','U₂'),
        'pairof': parallel('ƒ(x)','g(x)'),
        'parallel': parallel('ƒ₁','ƒ₂'),
        'pathlong': circuit(tree,edge,mark=(4,6))+path('M18 9L75 20L139 40',TEAL,width=4),
        'peaks': columns([18,26,50,39,24,44],2)+path('M11 35H155',AMBER,width=2),
        'piped': trio('FF','ƒ','FF'),
        'pipeline': links('ƒ₁','ƒ₂'),
        'plateau': path('M14 9V70H152')+path('M24 15L53 41L82 58H145',TEAL,width=3),
        'pmstatus': table('0 → unsat','… → sat',active=0),
        'polynomial': table('a ⊕ b','a + b − 2ab',active=1),
        'popcount': bits('1010',(0,2),24)+text(82,66,'Σ = 2',TEAL),
        'ports10': table('PI = 10','PO = 3',active=-1),
        'pred': transition('Q','bad','T'),
        'prefix': table('a₀', 'a₀ ◦ a₁','a₀ ◦ a₁ ◦ a₂',active=2),
        'products': parallel('a·b','c·d', False),
        'prune': (circuit(tree,edge,mark=(4,),drop=(5,)) + xmark(75,60)),
        'qbf': table('∃p  ∀x','f(p,x) = 1',active=1),
        'quant': table('∃x    f₀ ∨ f₁','∀x    f₀ ∧ f₁',active=-1),
        'rare': columns([34,58,39,6,49,27],3),
        'reach': (dot(82,40,BLUE,36)+dot(82,40,MIST,34)+dot(82,40,TEAL,23)
                  +dot(82,40,MINT,21)+dot(82,40,TEAL,9)),
        'reduced': table('Q₁ = Q₂', '(Q₁,Q₂) → Q₁',active=1),
        'regular': cell(82,40,'ABC',72,TEAL,MINT),
        'retime': transition('FF','FF','ƒ'),
        'rewire': (path('M20 40H74L138 60',WIRE)+path('M74 40L138 20',TEAL,width=3)
                   + dot(20,40)+dot(74,40)+dot(138,60,AMBER)+dot(138,20,TEAL)+xmark(113,52)),
        'rewrite': table('a ∧ (a ∨ b)','a',active=1),
        'rise': transition('0','1','x'),
        'score': table('ŷ = y   ✓','ŷ ≠ y   ×',active=0),
        'separate': parallel('A(x)','B(y)', False),
        'signatures': table('u  0110','v  0110','w  0010',active=2),
        'size': table('AND = n','AND = m',active=1),
        'slot2': table('1   …', '2   LUT',active=1),
        'sort': (path('M14 21H148M14 59H148M82 21V59',BLUE)
                 + dot(82,21,TEAL,6)+dot(82,59,TEAL,6)),
        'sorted': bits('0011',(2,3)),
        'span': path('M19 35V15H145V35M60 69V49H104V69',TEAL,width=2.4)
                + ''.join(dot(x,35) for x in (19,40,61,82,103,124,145)),
        'spatial': circuit([(29,12),(59,35),(33,57),(94,17),(136,37),(115,64)],
                           '01 12 13 34 45 35',mark=(3,4,5)),
        'stats7': table('and = 20','lev = 7 (5.33)',active=1),
        'substitute': table('y = (a ∧ b) ⊕ c','u = a ∧ b','y = u ⊕ c',active=2),
        'sumcarry': table('S = a ⊕ b ⊕ c', 'C = ab + ac + bc',active=-1),
        'sumweights': table('w₁x₁ + w₂x₂','+ b',active=-1),
        'sym': table('1010 → f(2)', '0110 → f(2)',active=-1),
        'target': table('t = F', 'PO = O',active=1),
        'tied': (path('M15 18H46V62H81M46 18H81M124 40H154') + dot(46,18)
                 + box(81,9,43,62,TEAL,MINT)+text(103,44,'U',TEAL)),
        'tileone': tile('1 PO'),
        'trailing': table('x₀  x₁   Q₀  Q₁','y₀  y₁   D₀  D₁',active=-1),
        'transpose': table('10   11   01', '110   011',active=1),
        'unique': cell(82,40,'ƒ₁',46,TEAL,MINT),
        'unpipe': trio('','ƒ','')+xmark(24,40)+xmark(140,40),
        'verdict': table('✓','×','?',active=-1),
        'viewer': (box(21,6,122,56,BLUE,WHITE) + path('M82 62V73M62 73H102')
                   + circuit([(44,19),(44,50),(82,34),(118,34)],'02 12 23',mark=(2,))),
        'weights': table('2⁰   2¹   2²','1    2    4',active=-1),
        'whitebox': box(27,6,110,68,TEAL,WHITE) + cell(82,40,'ƒ(x)',60,TEAL,MINT),
        'xwave': bits('0X1X',(1,3),21)+bits('X1X0',(0,2),58),
        'zero': bits('0000'),
        'zeroff': ff + text(19,44,'0') + path('M29 40H57M109 40H145') + dot(145,40,TEAL),
        'zeros': table('c₁ = 0','c₂ = 0',active=-1),
    }
    return {'g9_' + key: value for key, value in scenes.items()}
