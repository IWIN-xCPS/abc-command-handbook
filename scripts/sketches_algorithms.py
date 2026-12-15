from sketches import (TEAL, MINT, INK, BLUE, AMBER, WHITE, WIRE, bits, path, cell,
                      table, text, dot, box, gate, arrow, trio, pair, tile)


def extras():
    def state(q, r, bad):
        c = AMBER if bad == '1' else TEAL
        return (text(31, 11, 'q') + text(31, 78, 'r')
                + cell(31, 28, q, 32) + cell(31, 55, r, 32)
                + path('M47 28H76M47 55H76M104 41H127')
                + box(75, 18, 30, 45, TEAL, MINT) + text(90, 46, '&', TEAL, 16)
                + text(138, 23, 'bad', c) + text(138, 47, bad, c, 17))
    def arc(q, d):
        return (text(28, 43, q, BLUE) + arrow(54, 40, 54) + text(135, 43, d, TEAL))
    def ladder(first, second):
        return (path('M12 20H37M12 30H37M12 40H37M78 30H91V37H112M87 47H112M87 57H112M149 47H159')
                + cell(57, 30, first, 42) + cell(130, 47, second, 40, TEAL, MINT))
    def rail(label, x, y):
        return dot(x,y,BLUE,10) + text(x,y+4,label,WHITE,12)
    def grid(route=False):
        return (''.join(path(f'M{x} 9v62M51 {x-42}h62') for x in (51,82,113))
                + (path('M51 9H113V40H51V71H113',TEAL,width=3.5) if route else '')
                + ''.join(dot(x,y,TEAL if route else BLUE,3) for x in (51,82,113) for y in (9,40,71)))
    def vars3(s1, s2, s3):
        return ''.join(cell(x,40,t,40) for x,t in zip((32,82,132),(s1,s2,s3)))
    def waveform():
        return (path('M8 65H156',WIRE)
                + path('M8 53H41V16H60V53H88V16H156',TEAL,width=2.7)
                + path('M41 9H60M41 6V12M60 6V12',AMBER,width=2.1))
    def crossing():
        return (path('M35 19H52L112 61H129M35 61H52L112 19H129')
                + ''.join(rail(t,x,y) for t,x,y in [('a',25,19),('b',25,61),('b',139,19),('a',139,61)]))
    def pathbuf():
        return (path('M13 19H87M117 19H149M13 61H149') + cell(50,19,'ƒ',30) + cell(50,61,'ƒ',30)
                + path('M87 7L117 19L87 31Z',TEAL,MINT)
                + cell(102,61,'ƒ',30))
    def abc(u,v,w):
        return trio(u,v,w)
    def lut_pair():
        return (path('M12 18H33M12 38H33M78 28H106M85 44H106M85 60H106M148 44H157')
                + box(33,10,45,36) + text(55,33,'LUT') + box(106,19,42,50,TEAL,MINT)
                + text(127,49,'LUT',TEAL))
    def levels():
        return path('M12 14H151M12 58H151') + dot(12,14) + dot(12,58) + cell(75,58,'ƒ') + cell(75,14,'ƒ') + cell(131,14,'ƒ')
    def new_gate():
        return path('M14 20H55V28M14 60H55V52M74 46H106M139 40H155') + cell(58,40,'∨',32) + cell(122,40,'∧',32,TEAL,MINT) + text(14,15,'b') + text(14,75,'c') + text(93,12,'a') + path('M93 14V33H107')
    def clone():
        return (text(12,20,'a') + text(12,64,'b')
                + path('M23 16H75M23 60H75M36 16L75 51M36 60L75 25M98 21H149M98 55H149')
                + dot(36,16) + dot(36,60) + cell(86,21,'&',29) + cell(86,55,'&',29))
    def double_and():
        return (path('M16 9L70 21L16 33M16 47L70 59L16 71M70 21L136 40L70 59')
                + cell(70,21,'∧',34)+cell(70,59,'∧',34)+cell(136,40,'∨',34,TEAL,MINT))
    items = {
        'bad00':state('0','0','0'), 'bad10': state('1','0','0'), 'bad11':state('1','1','1'),
        'badx0':state('X','0','0'), 'badxx':state('X','X','X'),
        'cross':crossing(), 'buf':pathbuf(), 'paths':levels(), 'lutpair':lut_pair(),
        'cascade':ladder('LUT','LUT'), 'grid':grid(), 'walk':grid(True),
        'pre':arc('00','10'), 'tie':pair('a∧b','b∧a','='), 'clones':clone(),
        'dup':pair('a∧b','a∧c','∨'), 'factor':new_gate(), 'reuse':gate('∧','a','t','y'),
        'cutpair':double_and(),
        'fx':vars3('abc','abd','abe'), 'xc':vars3('xc','xd','xe'),
        'cubes':table('0 0 1','0 1 0','1 1 1'), 'or0':gate('∨','b','0','b'),
        'and0':gate('∧','a','0','0'), 'and11':gate('∧','1','1','1'), 'enable':gate('∧','x','en','y'),
        'and3':tile('∧',3),'and4':tile('∧',4), 'maj':tile('MAJ',3), 'nand3':tile('NAND',3),
        'sample':bits('011',(1,2)), 'mask':bits('101',(0,2)), 'phase':table('q = 1','¬q = 0', active=1),
        'onehot':bits('0010',(2,)), 'zero':bits('00',(0,1)), 'high':bits('11',(0,1)),
        'yes':bits('1000',(0,)), 'unknown':bits('XX'), '01':bits('01',(1,)), '10':bits('10',(0,)),
        'group':table('a ∧ b = 0','a ∧ (b∨c) = 0'), 'split101':table('a ∧ b = 0','a ∧ (b∨c) = 1', active=1),
        'andin':gate('∧','a','c','t'), 'andout':gate('∧','t','b','y'),
        'ite':pair('a∧b','a∧¬b','∨'), 'equal':pair('u','a','='), 'neq':pair('u','a','≠'),
        'shortcut':table('b = 0','a ∧ b = 0', active=1),
        'sum':table('E8    MAJ₃','96    XOR₃', active=-1),
        'double':table('x₁ ∨ ¬x₂','x₂', active=1), 'prop':table('x₂ = 1','x₁ ∨ 0', active=1),
        'lat':abc('Q','Q','y'),
        'ab':gate('∧','a','b','x'), 'xcgate':gate('∧','x','c','y'),
        'frees':table('q₀ = x₀','q₁ = x₁'), 'map':table('0     Q₀','1     Q₁', active=1),
        'free':table('Q₀    PI','Q₁    FF', active=0), 'index':bits('0123',(1,)),
        'glitch':waveform(),
        'gain':table('3 − 1 = 2','Δ AND = −2'),
        'shell':table('q = 0','r = 1', active=-1),
        'set':table('F₀   {a,b}','F₁   {a,b}', active=-1),
        'varset':table('F₀   {a}','F₁   {b}', active=-1),
        'bdd':pair('ƒ|x=0','ƒ|x=1','='),
        'clk':pair('Q','D','='),
        'twin':pair('AND','OR','⊕'),
        'decode':table('00    0001','01    0010','10    0100', active=1),
        'weights':table('0   1   2   3','1   1   1   0', active=1),
        'cubegrid':path('M38 23H100V73H38ZM38 23L62 6H124V56L100 73M100 23L124 6M69 23V73M38 48H100L124 31M69 23L93 6M50 14H112V64',BLUE),
    }
    return {'alg-'+k:v for k,v in items.items()}
