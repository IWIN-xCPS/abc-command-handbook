"""Circuit witnesses and concrete intermediate states for ABC9 guides."""
from sketches import (TEAL, MINT, BLUE, MIST, WHITE, AMBER, WARN,
                      box, cell, gate, table, path, pair, text, dot, bits)


def extras():
    def outputs():
        return (path('M12 27H48M12 53H48M116 16H147M116 40H147M116 64H147')
                + box(48, 7, 68, 66, BLUE, MIST)
                + ''.join(text(95, y+4, tag, TEAL) + dot(147, y, TEAL)
                          for y, tag in [(16, 'y₀'), (40, 'y₁'), (64, 'y₂')]))

    def feedback():
        return (path('M20 30H58M76 39H104M138 39H151M143 39V69H31V52H58')
                + path('M46 20L76 27V53L46 60Z', BLUE, MIST)
                + path('M61 10V23', BLUE) + text(36, 13, 'EN')
                + text(55, 35, '1', BLUE, 11) + text(55, 53, '0', BLUE, 11)
                + text(10, 34, 'D') + cell(120, 39, 'Q', 32, TEAL, MINT)
                + dot(143, 39, TEAL, 3))

    def cascaded():
        return (box(29, 15, 42, 57) + box(104, 15, 42, 57, TEAL, MINT)
                + ''.join(path(f'M6 {y}H29') for y in [22,36,50,64])
                + ''.join(path(f'M83 {y}H104') for y in [22,36,50])
                + path('M71 44H78V64H104', AMBER, width=2.3) + path('M146 44H159')
                + text(50, 48, 'LUT') + text(125, 48, 'LUT', TEAL))

    def boundary(n):
        # Two cuts of the same r = (a b)(c d) tree, highlighted at their leaves.
        svg = path('M28 10L81 20 28 30M28 50L81 60 28 70M81 20L140 40 81 60')
        for i,(x,y,s) in enumerate([(18,10,'a'),(18,30,'b'),(18,50,'c'),(18,70,'d'),
                                    (81,20,'u'),(81,60,'v'),(140,40,'r')]):
            active = (n==4 and i<4) or (n==2 and i in (4,5))
            svg += dot(x, y, TEAL if active else BLUE, 9) + text(x, y+4, s, WHITE, 12)
        return svg

    def mux_tree():
        return (path('M10 20H39M10 60H39M69 20L102 40 69 60M134 40H155')
                + cell(52, 20, '4:1', 38) + cell(52, 60, '4:1', 38)
                + cell(118, 40, '2:1', 38, TEAL, MINT))

    def no_choice():
        return (path('M12 40H56M108 40H152') + cell(82, 40, 'x', 52, BLUE, MIST)
                + path('M13 68L151 11', AMBER, width=2.5))

    def stage(q, r, t):
        c,bg = (AMBER,WARN) if q and r else (TEAL,MINT)
        return (text(82, 15, f't = {t}', BLUE)
                + cell(33,40, f'Q={q}',52) + cell(131,40,f'R={r}',52)
                + path('M33 52V64H131V52')
                + cell(82,64, f'bad = {q*r}',72,c,bg))

    scenes = {
        'ports': outputs(), 'en': feedback(), 'cascade': cascaded(),
        'wide': boundary(4), 'tight': boundary(2), 'nodes': boundary(0),
        'mux8': mux_tree(), 'invisible': no_choice(),
        'q00': stage(0,0,0), 'q10': stage(1,0,1), 'q11': stage(1,1,2),
        'one': bits('10',(0,)), 'both': bits('11',(0,1)),
        'nor': gate('≥1','d₀','d₁','z',True),
        'cmpeq': pair('a ∧ b','a ∧ b','⊕'),
        'res': gate('⊕','u','c','y'), 'ab': gate('&','a','b','u'),
        'and1': gate('&','1','b','b'), 'andxy': gate('&','x','y','f'),
        'andp': gate('&','p','x','f'), 'and0': gate('&','p','0','0'),
        'hold0': gate('&','x','0','0'), 'muxsplit': pair('a ∧ b','c ∧ d','∨'),
        'eq': pair('a·b','b·a','≡'), 'ord': pair('u','v','≠'),
        'add1hot_1': table("a·b=0", "¬(a∨b)=0", active=1),
        'addflop_2': table("ff=0→1", "and=20", active=1),
        'anorm_2': table("72→56", "lev=18", active=1),
        'append_0': table("a·b", "c·d", active=1),
        'append_2': table("4 PI", "2 PO", active=1),
        'atree2_2': table("FA=8", "72/72", active=1),
        'bcore_1': table("x", "¬x", "c", active=2),
        'bidec_1': table("u=a·b", "v=c·d", active=1),
        'bmci_1': table("0", "1", "X", active=2),
        'bmcs_2': table("PO 0", "t=2", "bad=1", active=2),
        'cfraig_1': table("01→0", "10→0", active=1),
        'choice_1': table("f⊕g≡0", active=0),
        'cof_2': table("f(1,b)=b", active=0),
        'cofs_2': table("f(0,y)=0", "f(1,y)=y", active=1),
        'compare_2': table("One=0", "Two=0", active=1),
        'compress3rs_2': table("and=19", "lev=4", active=1),
        'cone_0': table("match", "mux", "parity", active=2),
        'cone_2': table("PI=9", "PO=2", active=1),
        'dc3_2': table("20→19", "7→4", active=1),
        'demiter_0': table("d₀∨d₁", active=0),
        'demiter_2': table("PO₀=d₀", "PO₁=d₁", active=1),
        'divide_2': table("A 10 PO", "B 10 PI", active=1),
        'drw_2': table("25→0", active=0),
        'dsd_0': table("f=ab∨cd", active=0),
        'dsd_1': table("{a,b}", "{c,d}", active=1),
        'edge_2': table("D=2 ✓", "D=1 ×", active=1),
        'equiv_1': table("{u,v}", "{w}", active=1),
        'esop_0': table("ab⊕ab⊕c", active=0),
        'esop_1': table("ab⊕ab=0", active=0),
        'esop_2': table("0⊕c=c", active=0),
        'exmap_0': table("0x6", "0110", active=1),
        'exmap_2': table("N=3", "SAT?", active=1),
        'extract_0': table("a⊕b⊕c", "a⊕b⊕d", active=1),
        'extract_2': table("u⊕c", "u⊕d", active=1),
        'filter_0': table("{Q₁,Q₂,u}", "{v,w}", active=1),
        'filter_1': table("-f→{Q₁,Q₂}", active=0),
        'filter_2': table("-g→{Q₁,Q₂,u}", active=0),
        'flow_2': table("AIG=5", "LUT=2", active=1),
        'flow2_2': table("7 LUT", "24 edges", "lev=2", active=2),
        'flow3_2': table("7 LUT", "lev=2", active=1),
        'fraig_2': table("UNSAT", "u≡v", active=1),
        'frames_1': table("Q₁=D₀", "Q₂=D₁", active=1),
        'frames_2': table("3 PI", "3 PO", active=1),
        'funabs_0': table("abcdefgh", active=0),
        'funabs_1': table("00,01,10→0", "11→cdefgh", active=1),
        'funabs_2': table("2", active=0),
        'funtrace_0': table("0x80", "10000000", active=1),
        'fx_0': table("abc", "abd", active=1),
        'fx_2': table("u·c", "u·d", active=1),
        'genmux_0': table("8→4", "4→2", "2→1", active=2),
        'genmux_2': table("8 data", "3 select", active=1),
        'gencomp_0': table("1111", "0000", active=1),
        'gencomp_1': table("15>0", active=0),
        'gencomp_2': table("−1<0", active=0),
        'genadder_0': table("8+8", "16 PI", active=1),
        'genadder_2': table("8 PO", active=0),
        'genprefix_2': table("255+255=510", "9 bits", active=1),
        'genrel_0': table("1,2→3", active=0),
        'genrel_2': table("00,01,10→0", "11→1", active=1),
        'glucose_0': table("x₂", "x₁∨¬x₂", active=1),
        'glucose_1': table("x₂=1", "x₁=1", active=1),
        'glucose_2': table("SAT", active=0),
        'if2_1': table("1×2", "2×3", "4×4", active=2),
        'if2_2': table("7 LUT", "24 edges", active=1),
        'if3_1': table("25 AND", "5 levels", active=1),
        'if3_2': table("7 LUT", "2 levels", active=1),
        'iff_2': table("4+3=7", active=0),
        'isonpn_1': table("¬(¬a∧¬b)", active=0),
        'jf_1': table("K≤4", active=0),
        'jf_2': table("22÷7≈3.14", active=0),
        'kf_1': table("JF=22", "KF=24", active=1),
        'kf_2': table("7 LUT", "3 levels", active=1),
        'lcorr_0': table("Q₁(0)=Q₂(0)", active=0),
        'lcorr_1': table("Q₁=Q₂", "⇒Q₁′=Q₂′", active=1),
        'lutabsorb_0': table("t=ab", "f(t,b,c,d)", active=1),
        'lutabsorb_1': table("a,b,b,c,d", active=0),
        'lutabsorb_2': table("{a,b,c,d}", "K=4", active=1),
        'mf_1': table("cost=1", "refs=2", active=1),
        'mf_2': table("1÷2=0.5", active=0),
        'mfs2_2': table("7 LUT", "lev=3", active=1),
        'miter_1': table("f⊕f=0", active=0),
        'miter_2': table("1 PO", "0 AND", active=1),
        'mlgen_2': table("train", "valid", "test", active=2),
        'muxdec_0': table("10 inputs", active=0),
        'muxdec_1': table("4 select", "6 data", active=1),
        'muxdec_2': table("2⁴=16", active=0),
        'nf3_2': table("4.90→3.20", "21.50→25.00", active=1),
        'print_truth_1': table("00,01,10→0", "11→1", active=1),
        'print_truth_2': table("1000₂", "0x8", active=1),
        'qbf_2': table("∃p ∀x", "UNSAT", active=1),
        'qvar_1': table("x=0→0", "x=1→p", active=1),
        'qvar_2': table("∃x→p", "∀x→0", active=1),
        'regio_0': table("10 PI", active=0),
        'regio_2': table("3 PO", "13 FF", active=1),
        'resub_0': table("y=(a·b)⊕c", active=0),
        'rex2gia_2': table("q₁→q₂", "b", active=1),
        'sat_1': table("a=b=1", active=0),
        'sat_2': table("SAT", active=0),
        'satenum_2': table("¬a∨¬b", "UNSAT", active=1),
        'scl_2': table("2 FF", active=0),
        'sim_gen_0': table("00", "10", "11", active=2),
        'sim_gen_1': table("a=011", "b=001", active=1),
        'sim_gen_2': table("64 bits", active=0),
        'symfun_0': table("110", "011", active=1),
        'symfun_1': table("Σ=2", active=0),
        'symfun_2': table("2≥2", "y=1", active=1),
        'syn3_2': table("20 AND", "lev=5", active=1),
        'syn4_1': table("20→21", "5→4", active=1),
        'syn4_2': table("+1 AND", "−1 level", active=1),
        'times_2': table("4 PI", "2 PO", "2 AND", active=2),
        'uif_0': table("u=F(a)", "v=F(b)", active=1),
        'uif_1': table("a=b", active=0),
        'uif_2': table("u=v", active=0),
        'unate_1': table("y=0: 0→0", "y=1: 0→1", active=1),
        'unate_2': table("f₀≤f₁", active=0),
        'unmap_0': table("7 LUT", "lev=3", active=1),
        'unmap_2': table("22 AND", "lev=7", active=1),
    }
    return {'learnG_' + k:v for k,v in scenes.items()}
