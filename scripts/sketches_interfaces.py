"""Small diagrams for file formats, ports, mapping and inspection."""


def extras():
    from sketches import (BLUE, TEAL, AMBER, WHITE, WIRE, MIST, MINT, WARN,
                          box, path, dot, text, cell, table, bits, gate, tile,
                          arrow, pair, circuit, document)

    def triplet(names):
        return ''.join(cell(31 + i * 51, 40, name, 44, TEAL if i == 1 else BLUE,
                            MINT if i == 1 else MIST) for i, name in enumerate(names))

    def drive(w, color=TEAL):
        return (path('M8 40H156') + box(82 - w // 2, 40 - w // 3, w, 2 * (w // 3), color, WHITE)
                + text(82, 44, 'ƒ', color, 15))

    def ports(n, m, label):
        graphic = box(45, 9, 74, 62, BLUE, MIST) + text(82, 45, label, BLUE, 15)
        for count, x, dx, ink in [(n, 45, -24, BLUE), (m, 119, 24, TEAL)]:
            for i in range(count):
                y = 40 + (2*i + 1 - count)*min(9, 29//max(1,count))
                graphic += path(f'M{x} {y}h{dx}', ink) + dot(x+dx, y, ink, 2)
        return graphic

    def pinflow():
        return (path('M25 20L80 40 25 60M80 40L136 13M80 40H136M80 40L136 67')
                + cell(80, 40, 'ab', 35, TEAL, MINT)
                + cell(22, 20, 'a', 26) + cell(22, 60, 'b', 26)
                + cell(136, 14, 'abc', 39) + cell(136, 40, 'x', 39) + cell(136, 66, 'y', 39))

    def depth():
        result = ''
        for i, n in enumerate([7, 5, 4]):
            y = 7 + i * 24
            result += text(14, y + 13, i)
            for j in range(n):
                result += box(30 + 18*j, y, 14, 16, TEAL if n <= 5 else BLUE,
                              MINT if n <= 5 else MIST, 2)
        return result + path('M118 5v70', AMBER, width=1.6)

    def ram():
        return (box(44, 6, 78, 68, BLUE, WHITE) +
                ''.join(box(51, 12 + 15*r, 64, 11, TEAL if r == 2 else WIRE,
                            MINT if r == 2 else MIST, 2) for r in range(4)) +
                arrow(12, 47, 31) + arrow(122, 47, 30))

    def buffers():
        return (path('M13 40H61V17H139M61 40V63H139') + dot(13, 40) + dot(61, 40)
                + path('M76 5L104 17 76 29ZM76 51L104 63 76 75Z', TEAL, MINT)
                + dot(139, 17, TEAL) + dot(139, 63, TEAL))

    def kmap():
        return (text(52, 16, '00', BLUE, 12) + text(80, 16, '01', BLUE, 12)
                + text(108, 16, '11', BLUE, 12) + text(136, 16, '10', BLUE, 12)
                + text(21, 37, '0') + text(21, 62, '1')
                + ''.join(box(39+i*28, 21+j*25, 26, 23, TEAL if i in (1, 2) else WIRE,
                              MINT if i in (1, 2) else WHITE, 2)
                          + text(52+i*28, 37+j*25, int(i in (1, 2)))
                          for i in range(4) for j in range(2)))

    def tiles():
        return ''.join(box(15+34*i, y, 27, 22, c, bg, 3)
                       + text(28+34*i, y+15, 'K4', c, 11)
                       for y, n, c, bg in [(11, 4, BLUE, MIST), (46, 3, TEAL, MINT)]
                       for i in range(n))

    return {
        'ix_pi': table('PI₀ = a', 'PI₁ = b', active=-1),
        'ix_tree_cut': (circuit([(20, 12), (20, 31), (20, 49), (20, 68), (77, 22), (77, 59), (136, 40)],
                                '04 14 25 35 46 56', mark=(6,))
                        + path('M40 5v70', AMBER, width=2.5)
                        + ''.join(dot(40, y, AMBER, 3) for y in [16, 28, 52, 65])),
        'ix_limit': table('K = 4', 'N = 8', active=-1),
        'ix_depth': depth(),
        'ix_pinflow': pinflow(),
        'ix_pilot': ports(10, 3, 'pilot'),
        'ix_basic': ports(2, 1, 'ƒ'),
        'ix_single': ports(1, 1, 'ƒ'),
        'ix_empty': ports(0, 1, 'ƒ'),
        'ix_sop': table('nd  14', 'cube  19', 'lev  7', active=-1),
        'ix_aig': table('and  20', 'lev  7', active=-1),
        'ix_fields': table('SOP   nd', 'AIG   and', 'lev', active=2),
        'ix_gate2': document('and.v', 'gate2'),
        'ix_diff': gate('⊕', '0', '1', '1'),
        'ix_mismatch': table('AND = 0', 'OR = 1', active=1),
        'ix_inputs10': bits('10', (0,)),
        'ix_names': table('a, b, …, sel', 'match', 'mux, parity', active=0),
        'ix_pin': table('GATE', 'PIN *', active=1),
        'ix_unmap': table('nd  13', 'edge  28', 'cube  16', active=2),
        'ix_live': table('nd  13', 'edge  28', 'lev  4', active=2),
        'ix_outputs': table('abc', 'x', 'y', active=-1),
        'ix_threshold': text(82, 22, 'lev ≤ 5', TEAL, 15) + bits('011', (1, 2), 51),
        'ix_enc': table('assign', 'CELL', 'lut4', active=2),
        'ix_tiles': tiles(),
        'ix_cnf': document('gate.cnf', 'p cnf 5 5'),
        'ix_or': gate('≥1', 'p', 'q', 'z'),
        'ix_andpq': gate('&', 'p', 'q', 'z'),
        'ix_cross': pair('ab', 'cd', '∨'),
        'ix_ram': ram(),
        'ix_buffer': buffers(),
        'ix_kmap': kmap(),
        'ix_small': drive(34),
        'ix_large': drive(84),
        'ix_mid': drive(56, BLUE),
        'ix_sizing': triplet(['S', 'M', 'L']),
        'ix_frac': text(82, 47, '2 / 3 ≈ 66.7%', TEAL, 17),
        'ix_band': table('n−1   …   0', 'Aᵢ ∧ Bᵢ', active=1),
        'ix_tree': circuit([(16, 13), (16, 38), (16, 68), (79, 26), (142, 46)],
                           '03 13 34 24', '   &⊕', (3, 4)),
        'ix_cancel': box(40, 16, 84, 48, AMBER, WARN, 9)
                     + path('M67 26L97 54M97 26L67 54', AMBER, width=4),
        'ix_memory': box(25, 8, 114, 64, WIRE, WHITE)
                     + ''.join(box(31+i*26, 15+j*26, 23, 23, TEAL if j else BLUE,
                                   MINT if j else MIST, 3) + text(43+i*26, 31+j*26, 'Q')
                               for j in range(2) for i in range(4)),
        'ix_mac': gate('×', 'A', 'B', 'Y'),
        'ix_domain': table('x ∈ {0,1,2}', '00  01  10', active=1),
        'ix_swap': path('M28 17L136 63M28 63L136 17', TEAL, width=2.6)
                   + cell(24, 17, 'a', 30) + cell(24, 63, 'b', 30)
                   + cell(140, 17, 'b', 30) + cell(140, 63, 'a', 30),
        'ix_swap0': path('M28 17L136 63M28 63L136 17', TEAL, width=2.6)
                    + cell(24, 17, '0', 30) + cell(24, 63, 'i', 30)
                    + cell(140, 17, 'i', 30) + cell(140, 63, '0', 30),
        'ix_ports': table('PI₀  a', 'PI₁  b', 'PO₀  y', active=2),
        'ix_bin8': bits('1000', (0,)),
        'ix_ab': bits('ab'),
        'ix_pq': bits('pq'),
        'ix_clock': table('CLK   EN', 'SET   RST', active=-1),
        'ix_carry': tile('CARRY4', 4),
        'ix_srl': tile('SRL', 2),
        'ix_dsp': tile('DSP', 2),
        'ix_nf': tile('NF', 2),
    }
