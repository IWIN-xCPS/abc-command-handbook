"""Small circuit drawings shared by Markdown, Pages and the offline reader.

Every scene uses a 164 x 80 canvas. Blue is the incoming structure, teal
highlights a selection or result and amber marks a mismatch or deletion.
"""
from html import escape

BLUE = '#215ac0'
TEAL = '#007566'
INK = '#193959'
AMBER = '#ad4c18'
WIRE = '#567692'
MIST = '#e4efff'
MINT = '#d5f5eb'
WARN = '#ffebd7'
WHITE = '#ffffff'


def path(d, color=WIRE, fill='none', width=1.8):
    return (f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}" '
            'stroke-linejoin="round" stroke-linecap="round"/>')


def box(x, y, w, h, color=BLUE, fill=MIST, radius=5):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{radius}" '
            f'fill="{fill}" stroke="{color}" stroke-width="1.6"/>')


def dot(x, y, color=BLUE, r=4):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{color}"/>'


def text(x, y, value, color=INK, size=13, weight=600):
    return (f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" '
            f'fill="{color}" text-anchor="middle">{escape(str(value))}</text>')


def cell(x, y, label, w=40, c=BLUE, bg=MIST):
    return box(x-w//2, y-12, w, 24, c, bg) + text(x, y+4, label, c)


def arrow(x, y, length, c=TEAL):
    return path(f'M{x} {y}h{length}m-5 -5l5 5 -5 5', c, width=2.2)


def circuit(points, edges, labels='', mark=(), drop=()):
    # Each edge is a pair of vertex indices. Labelled vertices are logic operators.
    svg = ''
    for src, dst in edges.split():
        a, b = int(src), int(dst)
        x, y = points[a]
        u, v = points[b]
        svg += path(f'M{x} {y}L{u} {v}', AMBER if b in drop else TEAL if b in mark else WIRE)
    for i, (x, y) in enumerate(points):
        color = AMBER if i in drop else TEAL if i in mark else BLUE
        op = labels[i:i+1].strip()
        if op:
            svg += dot(x, y, color, 11) + text(x, y+4, op, WHITE, 13)
        else:
            svg += dot(x, y, color)
    return svg


def gate(op='&', a='a', b='b', y='y', invert=False):
    return (text(19, 30, a) + text(19, 60, b)
            + path('M32 25H64M32 55H64M100 40H131')
            + box(61, 16, 42, 48, TEAL, MINT, 8) + text(82, 46, op, TEAL, 17)
            + (dot(108, 40, TEAL, 5) + dot(108, 40, WHITE, 3) if invert else '')
            + text(144, 44, y, TEAL))


def document(tag, detail=''):
    w = max(64, min(132, 21 + len(tag)*9))
    x = 82-w//2
    return (path(f'M{x} 6h{w-14}l14 14v54h-{w}z', BLUE, WHITE)
            + path(f'M{x+w-14} 6v14h14', BLUE, MIST)
            + box(x-5, 27, w+10, 23, BLUE, BLUE, 4)
            + text(82, 43, tag, WHITE, 13 if len(tag)>11 else 14)
            + (text(82, 66, detail, TEAL, 12) if detail else
               path(f'M{x+10} 58h{w-20}M{x+10} 65h{w-34}', WIRE, width=1.3)))


def table(*rows, active=0):
    w = max(82, min(152, max(map(len, rows))*9+17))
    x, h = 82-w//2, min(26, 72//len(rows))
    y = 40-len(rows)*h//2
    svg = box(x, y, w, h*len(rows), WIRE, WHITE)
    for i, row in enumerate(rows):
        if i == active:
            svg += box(x, y+i*h, w, h, TEAL, MINT, 4)
        svg += text(82, y+i*h+h//2+4, row, TEAL if i == active else INK)
    return svg


def bits(s, active=(), y=40):
    w = min(34, 144//len(s))
    return ''.join(cell(82+(2*i+1-len(s))*w//2, y, bit, w-4, TEAL, MINT)
                   if i in active else cell(82+(2*i+1-len(s))*w//2, y, bit, w-4)
                   for i, bit in enumerate(s))


def trace():
    return (path('M14 13v56h138M47 8v60M86 8v60M125 8v60', '#c6d7e8', width=1.3)
            + path('M14 31h33V13h39v18h39V13h27', BLUE, width=2.6)
            + path('M14 62h72V44h39v18h27', TEAL, width=2.6))


def columns(values, selected=-1):
    return path('M14 69H151') + ''.join(
        box(20+i*22, 68-v, 14, v, TEAL if i == selected else BLUE,
            TEAL if i == selected else MIST, 3) for i, v in enumerate(values))


def tile(tag, n=3):
    return (''.join(path(f'M21 {40+16*i-8*(n-1)}H50') for i in range(n))
            + path('M114 40h30') + box(50, 9, 64, 62, TEAL, MINT, 7)
            + text(82, 45, tag, TEAL, 15))


def feedback():
    return (path('M32 26H134V63H32V26') + path("M68 58l-5 5 5 5", TEAL, width=2.2)
            + cell(32, 26, 'Q') + cell(132, 26, 'Q′', 42, TEAL, MINT)
            + dot(82, 26, TEAL, 11) + text(82, 30, 'ƒ', WHITE, 15))


def pair(top, bottom, op='⊕'):
    return (path('M12 40h8V20h89L132 40 109 60H20V40M132 40h22')
            + cell(63, 20, top, 66) + cell(63, 60, bottom, 66, TEAL, MINT)
            + dot(132, 40, BLUE, 13) + text(132, 45, op, WHITE, 16))


def trio(a, b, c):
    return (arrow(44, 40, 14) + arrow(104, 40, 14)
            + cell(24, 40, a, 38) + cell(82, 40, b, 38)
            + cell(140, 40, c, 38, TEAL, MINT))


def scenes():
    tree = [(18, 9), (18, 29), (18, 51), (18, 71), (75, 20), (75, 60), (139, 40)]
    links = '04 14 25 35 46 56'
    cone = circuit(tree, links, mark=(6,))
    chain = circuit([(8, 8), (8, 33), (56, 68), (98, 68), (49, 21), (93, 34), (140, 46)],
                    '04 14 45 25 56 36', '    &&&', (6,))
    aig = circuit(tree, links, '    &&&', (6,))
    cut = cone + path('M92 7v66', AMBER, width=2.5) + dot(92, 25, AMBER) + dot(92, 55, AMBER)
    net = circuit([(9, 17), (9, 63), (56, 18), (56, 61), (107, 40), (150, 13), (150, 66)],
                  '02 12 13 24 34 45 46', mark=(4, 5, 6))
    shared = circuit([(24, 17), (24, 63), (82, 40), (141, 17), (141, 63)],
                     '02 12 23 24', '  &', (2,))
    bank = lambda tag: (box(38, 8, 100, 54, WIRE, WHITE) + box(32, 14, 100, 54, BLUE, MIST)
                        + box(26, 20, 100, 54, TEAL, WHITE) + text(76, 52, tag, TEAL, 15))
    return {
        'net': net, 'tree': cone, 'chain': chain, 'aig': aig, 'cut': cut, 'shared': shared,
        'gia': box(6, 22, 152, 36, BLUE, WHITE) + bits('01234', (3, 4)),
        'pair': pair('A', 'B'), 'miter': pair('L(x)', 'R(x)'),
        'compare': pair('f(x)', 'g(x)', '?'),
        'and': gate(), 'xor': gate('⊕'), 'or': gate('≥1'), 'not': (text(17, 44, 'x') + path('M30 40H130') + path('M56 16L102 40L56 64Z', BLUE, MIST)
                + dot(108, 40, BLUE, 6) + dot(108, 40, WHITE, 4) + text(144, 44, '¬x')),
        'mux': (path('M18 25H60M18 55H60M106 40H146M82 3V15')
                + path('M60 7L106 22V58L60 73Z', TEAL, MINT)
                + text(80, 44, 'MUX', TEAL, 12)),
        'sop': table('11– 1', '0–1 1'), 'truth': table('x → 0 0 1 1', 'y → 0 1 0 1', 'f → f₀ f₁ f₂ f₃', active=2),
        'cover': table('1 – 0 –', '0 1 1 –', '– 0 1 1'),
        'cube': bits('1–0–', (0, 2)), 'bits': bits('1010', (0, 2)),
        'lut': tile('LUT', 4), 'cell': tile('CELL'), 'nand': gate('&', 'a', 'b', 'y', True),
        'lib': bank('LIB'), 'store': bank('ABC'), 'saved': bank('AIG'),
        'bdd': (path('M25 40L82 16 139 40M25 40L82 65')
                + dot(25,40,BLUE,11) + text(25,44,'x',WHITE)
                + dot(82,16,BLUE,11) + text(82,20,'y',WHITE)
                + cell(82,65,'0',26) + cell(139,40,'1',26,TEAL,MINT)
                + path('M82 27V53') + text(44,18,'1') + text(44,70,'0')
                + text(95,45,'0') + text(119,17,'1')),
        'dsd': circuit(tree, links, '    &⊕∨', (4, 5)),
        'groups': (box(10, 9, 65, 62, BLUE, MIST, 14) + box(89, 9, 65, 62, TEAL, MINT, 14)
                   + ''.join(dot(x, y, c, 5) for x, y, c in [(25, 24, BLUE), (39, 54, BLUE),
                      (57, 31, BLUE), (107, 38, TEAL), (132, 24, TEAL), (133, 55, TEAL)])),
        'state': feedback(), 'wave': trace(), 'frames': trio('t', '+1', '+2'),
        'ff': path('M15 40H149') + box(44, 12, 76, 56, BLUE, WHITE) +
              path('M44 54l8 6 -8 6', BLUE) + text(60, 44, 'D') + text(104, 44, 'Q', TEAL),
        'io': path('M12 21H53M12 40H53M12 59H53M111 29H153M111 51H153') +
              box(53, 9, 58, 62, BLUE, MIST) + text(82, 45, 'ƒ', BLUE, 19),
        'counter': bits('0110', (1, 2), 21) + bits('0111', (3,), 57),
        'cnf': table('a ∨ ¬b', 'b ∨ c', '¬a ∨ c'),
        'sat': table('SAT', 'UNSAT', '?', active=-1),
        'witness': table('x = cex', 'bad(x) = 1', active=1),
        'proof': table('Init ⇒ F', 'F ∧ T ⇒ F′', 'F ⇒ P', active=1), 'check': table('0', '1', '?', active=-1),
        'cycle': path('M37 41a45 32 0 1 1 12 21l-1 11m1 -11 11 2', TEAL, width=2.6) +
                 text(82, 45, 'i + 1', TEAL, 15),
        'bars': columns([12, 30, 47, 58, 36, 19], 3),
        'stats': table('i/o   lat', 'and   lev', active=1),
        'timing': path('M10 67H151M12 60H43V43H79V26H112V11H148', BLUE, width=2.5)
                  + path('M103 64V11', AMBER) + text(48, 20, 'Δt', AMBER),
        'plot': path('M16 9V68H150') + path('M21 17L50 28L79 23L111 52L145 56', TEAL, width=3)
                + ''.join(dot(x, y, TEAL) for x,y in [(21,17),(50,28),(79,23),(111,52),(145,56)]),
        'pins': (path('M38 16L80 40 38 64M80 40L127 16M80 40L127 64')
                 + dot(80, 40, TEAL, 10) + ''.join(dot(x,y) for x in (38,127) for y in (16,64))),
        'layout': box(26, 8, 112, 64, BLUE, WHITE) +
                  ''.join(box(35+x, 16+y, w, 12, TEAL, MINT, 2)
                          for x,y,w in [(0,0,54),(62,0,31),(21,18,72),(0,36,36),(44,36,36)]),
        'bus': path('M14 40H147M76 52l13 -24', BLUE, width=4) + text(82, 18, 'n') +
               dot(14, 40) + dot(147, 40, TEAL),
        'math': gate('+', 'A', 'B', 'S'), 'operator': tile('ƒ(x)', 2),
        'list': table('1   ─────', '2   ───', '3   ────',  active=1),
        'script': document('abc.rc', '> _'), 'shell': table('abc > _', '…'),
        'file': document('…'), 'binary': document('1010', '0011'),
        'parse': table('x  =  a & b', 'a    &    b', active=1),
        'ports': table('PI    a, b', 'PO    y'),
        'levels': columns([10, 19, 28, 37, 46, 55], 5),
        'pack': (box(14, 11, 136, 58, TEAL, MINT) + bits('10110', (0, 2, 3))),
        'split': path('M16 40H81V15H137M81 40V65H137') + dot(16,40) + dot(81,40) +
                 dot(137,15,TEAL,7) + dot(137,65,TEAL,7),
        'join': path('M16 15H49V31H65M16 65H49V49H65M99 40H137') + dot(16,15) + dot(16,65) +
                cell(82,40,'ƒ',34,TEAL,MINT) + dot(137,40,TEAL,5),
        'seq': trio('Q', 'ƒ', 'Q′'), 'stages': trio('1', '2', '3'),
    }


def token(value):
    # Preserve command spelling, option case and literal equations.
    size = min(17, 156 // max(1, len(value)))
    w = min(154, max(58, len(value)*size*.74+24))
    return (box(round(82-w/2), 22, round(w), 36, TEAL, MINT, 8)
            + text(82, 45, value, TEAL, size))


def sequence(value):
    labels = value.split(',')
    extent = 160//len(labels)
    line = path('M19 41H145')
    for i, label in enumerate(labels):
        pos = 82+(2*i+1-len(labels))*extent//2
        color, bg = (TEAL, MINT) if label.endswith('z') else (BLUE, MIST)
        line += cell(pos, 41, label, min(40,extent-6), color, bg)
    return line


def vocabulary(keys):
    from sketches_algorithms import extras as algorithms
    from sketches_interfaces import extras as interfaces
    from sketches_gia import extras as gia
    from sketches_cases import alternatives, factor

    artwork = scenes()
    from examples_alg import extras as algorithm_examples
    from examples_io import extras as interface_examples
    from examples_gia import extras as gia_examples
    for batch in (algorithms(), interfaces(), gia(), algorithm_examples(), interface_examples(), gia_examples()):
        assert not artwork.keys() & batch.keys()
        artwork.update(batch)
    cases = alternatives(artwork)
    artwork.update({
        'factored': factor(True), 'expanded': factor(False),
        'weighted': table('w = 1, 1, 1','x = 1, 0, 1', active=1),
        'weighted-sum': table('1 + 0 + 1','Σ = 2', active=1),
        'enough': table('2 ≥ 2','y = 1', active=1),
        'output-phase': table('a, b → y', 'a, b → ¬y', active=1),
        'stage-left': trio('f', 'Q', 'g'),
        'stage-right': trio('f', 'g', 'Q'),
        'stage-move': (cell(82, 43, 'g') + path('M14 43H62M102 43H149')
                       + cell(30, 43, 'Q', 30, TEAL, MINT) + arrow(30, 18, 101)),
        'dangling': circuit([(11,20),(11,60),(68,20),(68,60),(145,20)],'02 12 13 24','  &&',drop=(3,))
                    + path('M94 52l16 16m0 -16 -16 16',AMBER, width=2.5),
        'cleaned': circuit([(11,20),(11,60),(68,20),(145,20)],'02 12 23','  &',mark=(2,)),
        'sat-loop': table('SAT?', 'ƒ → ƒ′', 'SAT?', active=2),
        'maxsum': table('8 × 15 = 120','1111000',active=1),
        'lut4': tile('LUT 4',4),
        'lut5': bits('abcde',(0,1)),
        'reach': pair('L(t)','R(t)','⊕'),
        'depth7': table('lev = 7','and = 20'),
        'proofinput': pair('a ∧ b','a ∨ b','⇒'),
        'cnf-and': table('y ∨ ¬a ∨ ¬b','¬y ∨ a','¬y ∨ b',active=-1),
        'ports3': bits('012'), 'constraint': bits('01c',(2,)),
        'xx': bits('AB',(1,)),
        'k6': table('K = 6','K = 8',active=-1),
        'k10': table('K = 10','K = 12',active=-1),
        'fns': pair('f(0,y)','f(1,y)','?'),
        'unat': table('0 → 1    +','1 → 0    −','↕         ±',active=-1),
        't0': table('t = 0','P(0)?',active=1),
    })
    files = {'AIGER','BLIF','Verilog','CNF','PLA','GENLIB','JSON','DOT',
             'SMT-LIB','DIMACS','SDF','Liberty','MiniAIG'}
    for key in sorted(keys):
        prefix, _, label = key.partition(':')
        if key in files:
            artwork[key] = document(key)
        elif prefix=='file':
            artwork[key] = document(label)
        elif prefix=='tag':
            artwork[key] = token(label)
        elif prefix=='passes':
            artwork[key] = sequence(label)
    return artwork, cases
