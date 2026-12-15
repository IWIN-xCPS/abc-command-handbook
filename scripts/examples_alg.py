"""Worked traces, cuts and logic cones for synthesis and verification."""
from sketches import (AMBER, BLUE, INK, MINT, MIST, TEAL, WHITE, WIRE, arrow,
                      box, cell, dot, gate, pair, path, table, text)


def extras():
    def timing(buffered):
        s = (path('M12 20H152M12 60H152') + cell(54, 20, 'f', 34)
             + cell(54, 60, 'g', 34) + cell(113, 60, 'h', 34)
             + text(8, 13, 'a') + text(156, 13, 'y'))
        if buffered:
            s += path('M98 8L129 20L98 32Z', TEAL, MINT)
        return s

    def timeline(values, active=(), axis='t'):
        s = ''
        for i, value in enumerate(values):
            x = 27 + i*55
            if i:
                s += arrow(x-34, 46, 13)
            c,bg = (TEAL,MINT) if i in active else (BLUE,MIST)
            s += text(x, 21, axis+str(i), c) + cell(x, 46, value, 36, c, bg)
        return s

    def trace_bank(save):
        a, b = ('CEX', 'copy') if save else ('copy', 'CEX')
        return (text(39, 19, a, BLUE) + text(125, 19, b, TEAL)
                + cell(39, 45, '11', 52) + arrow(68,45,28)
                + cell(125,45,'11',52,TEAL,MINT))

    def cex_trace():
        return (text(19,18,'t') + text(19,42,'en') + text(19,69,'bad')
                + ''.join(text(x,18,t,BLUE) for x,t in ((50,0),(93,1),(137,2)))
                + path('M37 26H157M72 6V74M115 6V74','#dae5f2')
                + path('M37 34H115',BLUE,width=3)
                + text(137,44,'–',WIRE)
                + path('M37 70H115V56H157',AMBER,width=3))

    def cut(fused):
        s = (path('M11 14L57 29 11 44M57 29L117 43 57 67M117 43H154')
             + dot(11,14)+dot(11,44)+dot(57,67))
        if fused:
            return (path('M10 14L83 37 10 42M10 68L83 37H153')
                    + box(52, 14, 63,48, TEAL,MINT) + text(84,43,'abc',TEAL,16))
        return s + cell(57,29,'ab',35) + cell(117,43,'∧',34,TEAL,MINT)

    def dup():
        return (path('M41 19H67M41 62H67M83 19H152M83 62H152')
                + ''.join(text(24, y+4, 'a,b',BLUE) + cell(86,y,'ab',38) for y in [19,62]))

    def cascade():
        return (path('M9 20H36M9 33H36M9 46H36M72 33H104M88 45H104M88 57H104M141 45H157')
                + box(36,10,36,46) + text(54,38,'L₁')
                + box(104,22,37,46,TEAL,MINT) + text(123,50,'L₂',TEAL)
                + text(87,25,'r',TEAL))

    def mux_bdd():
        return (path('M82 17L36 61M82 17L128 61')
                + text(41,32,'0',BLUE) + text(122,32,'1',TEAL)
                + cell(82,17,'s',32) + cell(36,61,'b',32)
                + cell(128,61,'a',32,TEAL,MINT))

    def level_area(up):
        # Two bars share the same scale, in logic levels.
        s = path('M15 68H150')
        for x,v in [(38,7),(101,up)]:
            s += box(x,68-7*v,29,7*v,BLUE if v==7 else TEAL,MIST if v==7 else MINT)
            s += text(x+14,63-7*v,v)
        return s

    def stutter():
        return (path('M8 22H32V8H55V22H82V8H105V22H154',BLUE,width=2.4)
                + path('M8 43H154',TEAL,width=2.4)
                + text(82,69,'D = Q',TEAL,15))

    def changes():
        return (path('M8 28H64V10H154',BLUE,width=2.6)
                + path('M8 68H106V50H154',TEAL,width=2.6)
                + text(33,17,'D',BLUE) + text(33,58,'Q',TEAL)
                + path('M106 6V74',AMBER))

    def loop():
        return (cell(30,40,'s₀',34) + arrow(49,40,14) + cell(84,40,'s₁',34)
                + arrow(103,40,14) + cell(138,40,'s₂',34,TEAL,MINT)
                + path('M138 54V69H84V54m-5 6 5 -6 5 6',TEAL,width=2.3))

    def cut_size(n):
        return (''.join(path(f'M17 {40+(2*i-n+1)*3}L121 40') for i in range(n))
                + ''.join(dot(17,40+(2*i-n+1)*3,BLUE,2.7) for i in range(n))
                + cell(129,40,'f',36,TEAL,MINT) + text(85,14,'K = '+str(n)))

    def sequence(a,b,c):
        return (text(81,19,a,BLUE) + text(81,41,b,INK)
                + text(81,65,c,TEAL) + path('M18 14V61m-4 -4 4 4 4 -4',TEAL))

    def inverse():
        return (text(13,45,'D') + path('M24 40H139')
                + box(61,14,42,52,BLUE,MIST) + text(82,45,'¬q')
                + text(150,45,'q') + path('M61 52l8 5 -8 5',BLUE)
                + ''.join(dot(x,40,TEAL,6)+dot(x,40,WHITE,4) for x in (52,112)))

    def shift():
        return (text(15,45,'1') + path('M27 41H150') +
                cell(55,41,'q',35) + cell(111,41,'r',35,TEAL,MINT) +
                text(82,17,'q′ = 1',BLUE) + text(82,71,'r′ = q',TEAL))

    items = {
        'lutpair':(path('M12 18H33M12 38H33M78 28H106M85 44H106M85 60H106M148 44H157')
                + box(33,10,45,36) + text(55,33,'L₀') + box(106,19,42,50,TEAL,MINT)
                + text(127,49,'L₁',TEAL)),
        'stack2':table('AIG₀','AIG₁',active=-1),
        'short':(cell(28,40,'s',30)+arrow(47,40,64)+cell(133,40,'u',30,TEAL,MINT)),
        'lut4':(path('M9 14H36M9 26H36M9 38H36M9 50H36M72 32H104M88 44H104M88 56H104M88 68H104M141 50H157')
                + box(36,7,36,50) + text(54,36,'L₁')
                + box(104,24,37,50,TEAL,MINT) + text(123,54,'L₂',TEAL)
                + text(87,24,'r',TEAL)),
        'paths':timing(False), 'buf':timing(True), 'level2':table('a → y   2','g → h   2',active=-1),
        'pipeline':timeline(['00','10','11'],[2]), 'flag':timeline(['0','0','1'],[2]),
        'range':timeline(['0','1','2'],[0,1,2],'F'), 'shift':shift(),
        'input':table('en₀ = 1','en₁ = 1',active=-1),
        'test':table('t = 2','bad = 1',active=1),
        'clk':stutter(), 'onecycle':changes(),
        'save':trace_bank(True), 'load':trace_bank(False), 'cex':cex_trace(),
        'cached':table('CEX','en = 11','t = 2',active=1),
        'slice':table('F = 0','G = 2','0 ≤ t ≤ 2',active=2),
        'old':timeline(['s','…','u']),
        'bad':gate('∧','q','r','y'), 'bad11':gate('∧','1','1','1'),
        'safehold':table('q′ = en·¬r','r′ = ¬en·¬q',active=-1),
        'safestep':table('q′·r′','en·¬en·¬r·¬q','0',active=2),
        'safeinit':table('q₀ = r₀ = 0','bad₀ = 0',active=1),
        'prune':table('lat   2 → 0','and   3 → 0',active=-1),
        'keep':table('lat   2 → 2','and   3 → 3',active=-1),
        'complement':inverse(), 'first':table('q = 1','z = ¬q = 0',active=1),
        'reverse':table('z′ = ¬D','q = ¬z',active=-1),
        'loop':loop(), 'lasso':table('s₃ = s₁','s₁ → s₂ → s₁',active=1),
        'drf':table('3 − 2 = 1','Δ AND = −1'),
        'twolevel':cut(False),'fused':cut(True),'product':table('x = ab','y = xc',active=0),
        'duplicate':dup(),'mdd':mux_bdd(),'mux':table('s = 0  →  b','s = 1  →  a',active=-1),
        'sop':table('nd = 3','cube = 9','lev = 1',active=1),
        'cover':table('f = ab + ac','11–    1','1–1    1',active=0),
        'dc':gate('∧','x','0','0'), 'care':gate('∧','x','1','x'),
        'cascade':cascade(), 'lut1':table('a  b  c','r = a·b·c',active=1),
        'lut2':gate('∧','r','d','y'),
        'exact8':table('11 10 01 00','1   0   0   0',active=1),
        'exact1':table('a·b ≡ f ?','4 / 4',active=1),
        'maj':table('0 + 1 + 1 = 2','2 ≥ 2',active=1),
        'majority':table('1110 1000','E      8',active=1),
        'fa':table('a + b + c','2·C + S',active=1),
        'accept':table('x₁ = x₂ = 1','SAT',active=1),
        'witness':table('a = b = 1','a·b = 1',active=1),
        'zero':table('m = 1','UNSAT','m ≡ 0',active=2),
        'pdr':table('q·r = 1','q = r = 1',active=1),
        'inv':table('¬q ∨ ¬r','bad = 0',active=0),
        'k6':cut_size(6), 'k9':cut_size(9), 'k12':cut_size(12),
        'rs9':sequence('rwz','rs  -K 9','-N 2'),
        'rs6':sequence('rw','rs  -K 6','-N 2'), 'rs12':sequence('rwz','rs  -K 12','-N 2'),
        'lev4':level_area(4),
        'cnt97':table('97 − 20 = 77','77 − 48 = 29',active=1),
        'ncl':table('29 AIG','23 ƒ',active=1),
        'choice':pair('(ab)c','a(bc)','≡'),
        'choices':pair('f₁','f₂','≡'),
        'stack3':table('AIG₀','AIG₁','AIG₂',active=-1),
        'stack5':table('0    1    2','3    4',active=-1),
        'trace':table('t = max(3,6)','6',active=1),
        'input52':table('tₐ = 2','tᵦ = 5',active=1),

        'six':table('6 → 2⁶','64 bits',active=1),
        'hex':table('64 / 4','16',active=1),
        'pinshift':table('tₐ + dₐ = 3','tᵦ + dᵦ = 6',active=1),
        'clear':table('AIG₀   AIG₁','∅',active=1),
    }
    return {'learnA_'+name:svg for name,svg in items.items()}
