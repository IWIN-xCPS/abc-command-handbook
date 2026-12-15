"""Alternative circuit states and readouts for the worked examples."""
from sketches import (path, box, text, cell, dot, arrow, gate, pair, bits,
                      table, document, tile, BLUE, TEAL, AMBER, MINT, MIST, WHITE, INK)


def meter(value, maximum, unit):
    width = round(132 * value / maximum)
    return (text(82, 31, f'{unit} = {value}', INK, 16)
            + box(16, 43, 132, 13, MIST, MIST)
            + box(16, 43, width, 13, TEAL, TEAL))


def pipeline(values):
    svg = ''
    for i, state in enumerate(values):
        x = 26+56*i
        color, bg = (AMBER, '#ffebd7') if state=='11' else (TEAL, MINT)
        if i:
            svg += arrow(x-34, 43, 12)
        svg += text(x, 21, f't{i}', BLUE, 12) + cell(x, 43, state, 36, color, bg)
        svg += text(x, 71, f'bad={int(state=="11")}', color, 11)
    return svg


def sharing(inverted):
    if not inverted:
        return (text(17, 24, 'a') + text(17, 64, 'b') +
                path('M27 19L74 40 27 59M74 40H115V19H151M115 40V59H151')
                + dot(115, 40, TEAL, 3) + dot(74, 40, TEAL, 13) + text(74, 45, '&', WHITE))
    return (gate_pair('a','b','a','b') + dot(56, 69, AMBER, 5) + dot(56, 69, WHITE, 3))


def gate_pair(a, b, c, d):
    return ''.join(text(27,y+4,label)+path(f'M40 {y}h30') for y,label in
                   [(11,a),(29,b),(51,c),(69,d)]) + ''.join(
          box(70,y-14,38,28,BLUE,MIST) + text(89,y+4,'&') + path(f'M108 {y}h29') for y in [20,60])


def factor(shared):
    if not shared:
        return (gate_pair('a','b','a','c').replace('h29','h8') + path('M116 20L137 40 116 60')
                + dot(137, 40, TEAL, 13) + text(137, 44, '≥1', WHITE, 12))
    return (text(20, 17, 'a') + text(20, 43, 'b') + text(20, 71, 'c')
            + path('M30 13H83L119 34 63 54 30 39M63 54L30 67M119 34H153')
            + dot(63, 54, BLUE, 13) + text(63, 58, '≥1', WHITE, 12)
            + dot(119, 34, TEAL, 13) + text(119, 38, '&', WHITE))


def alternatives(art):
    """Both cases share the same plot scale where a magnitude is compared."""
    return {
        'strash': (sharing(False), sharing(True)),
        'refactor': (factor(False), factor(True)),
        'resub': (gate('&', 'a','t','y'), table('a,b,c = 110','t = 0','y ≠ 1',active=2)),
        'sweep': (gate('&','a','0','0'), gate('≥1','0','b','b')),
        'cleanup': (table('nd = 14','Δnd = 0'),table('a → pi0','match → po0')),
        'drf': (meter(20,20,'and'),meter(19,20,'and')),
        'drw': (meter(64,72,'and'),meter(56,72,'and')),
        'dc2': (meter(4,7,'lev'),meter(5,7,'lev')),
        'fraig': (pair('0','1','≠'),pair('1','1','=')),
        'ifraig': (table('f ⊕ g = 1','f ≠ g',active=1),table('f ⊕ g ≡ 0','f ≡ g',active=1)),
        'resyn': (meter(7,7,'lev'),meter(4,7,'lev')),
        'compress2': (meter(4,7,'lev'),meter(5,7,'lev')),
        'resyn2rs': (table('72 → 56','lev = 18'),table('5 → 3','lev = 2')),
        'bmc': (pipeline(['00','10']),pipeline(['00','10','11'])),
        'dsec': (pipeline(['00','10','10']),pipeline(['00','10','11'])),
        'miter': (gate('⊕','1','1','0'),gate('⊕','0','1','1')),
        'prove': (table('10','0 ⊕ 1 = 1','SAT',active=2),table('AND ⇒ OR','UNSAT',active=1)),
        'gia-b': (art['chain'],art['aig']),
        'gia-cec': (pair('0','0','='),pair('0','1','≠')),
        'gia-get': (table('ABC','nd = 14',active=1),table('GIA','and = 20',active=1)),
        'gia-put': (table('and = 20','lev = 5'),table('nd = 7','lev = 3')),
        'gia-ps': (table('and = 22','lev = 7'),table('LUT = 7','lev = 3')),
        'gia-dc2': (meter(7,7,'lev'),meter(4,7,'lev')),
        'gia-nf': (meter(15,21,'cell'),meter(21,21,'cell')),
        'gia-read': (document('AIGER','.aig'),document('MiniAIG','.aig')),
        'gia-write': (document('compact.aig'),document('demo.v','assign')),
        'read': (art['sop'],art['aig']),
        'read_aiger': (table('lat = 0','and = 20'),table('lat = 2','and = 3')),
        'read_blif': (bits('11–',(0,1)),bits('0–1',(0,2))),
        'read_verilog': (gate('&','1','0','0'),gate('&','1','1','1')),
        'read_genlib': (tile('AND3'),table('PIN *','A  B  C',active=1)),
        'print_io': (table('0 = a','9 = sel'), table('abc','x','y',active=-1)),
        'print_level': (table('≤ 5','2/3 ≈ 66.7%',active=1),table('0 = 7','1 = 5','2 = 4')),
        'print_stats': (table('nd = 14','cube = 19'),table('and = 20','lev = 7')),
        'unmap': (table('nd = 13','area = 20',active=1),table('nd = 13','cube = 16',active=1)),
        'write_aiger': (table('0   1   2','↓   ↓   ↓','0   1   2',active=2),
                        table('a   b   c','↓   ↓   ↓','a   b   c',active=2)),
        'write_blif': (table('001','parity = 1',active=1),table('011','parity = 0',active=1)),
        'write_cnf': (gate('&','1','1','1'),gate('&','1','0','0')),
        'write_verilog': (bits('0110',(3,)),bits('0110',(2,))),
    }
