"""Worked examples keyed by the circuit or record depicted."""
from sketches import (BLUE, TEAL, AMBER, WHITE, WIRE, MIST, MINT, WARN, INK,
                      box, path, dot, text, cell, table, bits, gate, tile, arrow, document)


def cut_view(side):
    # r = (ab)(cd). Each highlighted set intercepts every path to r.
    result = path('M23 10L78 21 23 31M23 49L78 59 23 70M78 21L140 40 78 59')
    for i, (x,y,label) in enumerate([(16,10,'a'),(16,31,'b'),(16,49,'c'),(16,70,'d'),
                                     (78,21,'u'),(78,59,'v'),(140,40,'r')]):
        chosen = (i<4 if side==4 else 4<=i<=5 if side==2 else i==6)
        c = TEAL if chosen else BLUE
        result += dot(x,y,c,9 if i<4 else 12)+text(x,y+4,label,WHITE,12)
    if side:
        x = 42 if side==4 else 108
        result += path(f'M{x} 7V73',AMBER,width=2.4)
    return result


def small_map():
    # Input a varies across columns, b down rows.
    return (text(31,16,'b / a')+text(77,16,0)+text(112,16,1)
            +text(31,40,0)+text(31,65,1)
            +''.join(box(61+x,21+y,32,24,TEAL if x and y else WIRE,
                        MINT if x and y else WHITE,3)+text(77+x,38+y,int(bool(x and y)))
                      for x in (0,35) for y in (0,26)))


def count_chart(data):
    largest = max(n for _,n in data)
    out = ''
    for i,(label,n) in enumerate(data):
        y = 14+25*i
        out += text(30,y+4,label,INK,12)
        if n:
            out += box(59,y-6,70*n/largest,12,TEAL,MINT,2)
        out += text(146,y+4,n,TEAL,13)
    return out


def decision():
    return (path('M48 40L103 16M48 40L103 64')
            +dot(41,40,BLUE,12)+text(41,44,'a',WHITE)
            +text(64,21,0)+text(64,68,1)
            +cell(116,16,'0',29)+cell(116,64,'b',29,TEAL,MINT))


def bdd_and():
    return (path('M23 39L77 13M23 39L79 62M79 62L137 15M79 62L137 64M77 13H137')
            +dot(23,39,BLUE,11)+text(23,43,'a',WHITE)
            +dot(79,62,BLUE,11)+text(79,66,'b',WHITE)
            +text(41,20,0)+text(40,64,1)+text(94,35,0)+text(111,77,1)
            +cell(137,15,'0',28)+cell(137,64,'1',28,TEAL,MINT))


def select():
    return (path('M45 28H68M45 54H68M107 41H137M86 19V27')
            +path('M68 16L107 29V54L68 67Z',TEAL,MINT)
            +text(86,14,'sel')+text(25,32,'left')+text(25,58,'right')
            +text(78,34,'1')+text(78,56,'0')+text(146,45,'y'))


def fanout():
    return (path('M16 40H69L137 12M69 40H137M69 40L137 67')
            +cell(33,40,'ab',33)+dot(69,40,TEAL)
            +''.join(cell(134,y,s,36,TEAL,MINT) for y,s in [(13,'abc'),(40,'x'),(67,'y')]))


def stage_chain():
    return (text(15,44,'en')+path('M30 40H144')+cell(57,40,'q',36)
            +cell(112,40,'r',36,TEAL,MINT)+text(82,16,'q′ = en')+text(82,71,'r′ = q'))


def aligned_rows(keys, values):
    step = 145//len(keys)
    return ''.join(text(82+(2*i+1-len(keys))*step//2,22,key,BLUE,12)
                   + cell(82+(2*i+1-len(keys))*step//2,47,val,step-4,TEAL,MINT)
                   for i,(key,val) in enumerate(zip(keys,values)))


def extras():
    drawings = {
        'cut4': cut_view(4),
        'cut2': cut_view(2),
        'root': cut_view(0),
        'map': small_map(),
        'bdd': bdd_and(),
        'branch': decision(),
        'select': select(),
        'chain': stage_chain(),
        'gates': count_chart([('And',9),('Or',2),('Other',3)]),
        'profile': count_chart([('AND2',1),('AND3',3),('NOR2',4)]),
        'fi': count_chart([('1',0),('2',13),('3',1)]),
        'fo': count_chart([('1',13),('2',0),('3',1)]),
        'share': count_chart([('0,1',1),('0,2',0),('1,2',0)]),
        'supp': count_chart([('match',8),('mux',7),('parity',3)]),
        'case': document('case.aig','AIGER'),
        'off': bits('10',(1,))+path('M126 32l16 16m0 -16 -16 16',AMBER,width=3),
        'and': gate('∧'),
        'ab': gate('∧','a','b','ab'),
        'n': gate('∧','a','b','n14'),
        'sum': gate('∨','a','b','y'),
        'ab3': tile('AND3',3),
        'pm': bits('11',(0,1)),
        'zero': bits('00',(0,1)),
        'ones': bits('10110',(0,2,3),21)+bits('11000',(0,1),57),
        'any': bits('1–',(0,)),
        'aiger': aligned_rows('MILOA', ['30','10','0','3','20']),
        't': aligned_rows(['00','01','10','11'],'0001'),
        'hp': (box(28,21,104,47,BLUE,MIST,1)+text(80,14,'5')+text(145,49,'3')
               +dot(28,46,TEAL)+dot(73,21,TEAL)+dot(132,68,TEAL)),
        'label': (path('M28 46L73 21 132 68')+dot(28,46,TEAL)+dot(73,21,TEAL)+dot(132,68,TEAL)),
        'uncertain': gate('ƒ','x','y','z'),
        'sizes': count_chart([('S',1),('M',2),('L',4)]),
        'status': document('state.log','SAT'),
    }
    records = {
        'read_aiger_3': 'M=I+L+A/10+0+20=30',
        'read_blif_2': '11– 1/0–1 1',
        'read_genlib_2': 'AND3:Y=A·B·C/PIN *',
        'read_cnf_1': '1 −2 0/2 0',
        'read_cnf_2': 'a ∨ ¬b/b',
        'read_pla_1': '11 11/10 01/01 01',
        'read_pla_2': '11 → AND/11,10,01 → OR',
        'read_pla_3': 'a ∧ b/a ∨ b',
        'read_plamo_2': '11 → 11/10 → 01/01 → 01',
        'read_plamo_3': '2+1+1=4',
        'espresso_2': '10,11 → 1–/01,11 → –1',
        'espresso_3': '11 10/–1 01/1– 01',
        'print_mint_3': 'SuppSize=2/MintCount=1',
        'print_dsd_2': 'A={a}/B={b}/A∩B=∅',
        'print_unate_2': 'b=0: 0→0/b=1: 0→1',
        'print_unate_3': 'unate=2',
        'print_npn_2': '4×2×2=16',
        'print_npn_3': '16÷2=8',
        'print_gates_3': '9÷14/64.29%',
        'print_sharing_1': '0 match/1 mux/2 parity',
        'print_supp_1': 'match/mux/parity',
        'print_supp_2': 'a…h/sel,a,b,e,f,g,h/c,d,k',
        'print_mffc_2': 'a,b',
        'print_mffc_3': 'Supp=2/Cone=1',
        'print_miter_2': 'N=1/?=1',
        'print_miter_3': 'a=b=1/y=1',
        'print_latch_3': 'Init0=2/Init1=0/InitDC=0',
        'print_status_1': 'Status=0',
        'print_status_2': '00 → 10 → 11',
        'print_status_3': 'Po=0/Frame=2',
        'print_delay_1': 'PI b/0.0',
        'print_delay_2': 'n14 1.0/n15 2.3/n16 3.6',
        'print_delay_3': 'n17 4.9/PO match',
        'print_genlib_2': 'AND2/Y=A·B/area=1.50',
        'print_genlib_3': 'PIN */1.0 ↑/1.0 ↓',
        'print_profile_2': 'NOR2 4/AND3 3/AND2 1',
        'aig_2': 'nd=14/aig=20',
        'alias_2': 'b → balance/rw → rewrite',
        'alias_3': 'b,rw,rf,b,rw/rwz,b,rfz,rwz,b',
        'amap_2': 'AND2 1.5/AND3 2.0',
        'amap_3': 'nd=14/area=22.00/delay=4.90',
        'emap_3': 'nd=15/area=21.00/delay=4.90',
        'append_3': 'I:O = 10:4/and=20',
        'muxes_2': 'a=0 → 0/a=1 → b',
        'comb_2': 'q,r → PI/q′,r′ → PO',
        'comb_3': 'I:O = 3:3/lat=0',
        'cone_2': 'match/abcdefgh',
        'cone_3': 'I:O = 8:1/nd=7',
        'bottommost_3': 'and=7/lev=2',
        'topmost_3': 'I:O = 5:3/and=2/lev=2',
        'dnsize_1': 'slack=20 ps',
        'dnsize_3': '20−8=12 ps',
        'double_2': '14+14=28/10+10=20',
        'double_3': 'I:O = 20:6/nd=28/lev=7',
        'frames_2': 'q₀=r₀=0/q₁=en₀/r₁=0',
        'frames_3': 'bad₀=0/bad₁=0/bad₂=en₀∧en₁',
        'genat_1': '3×1/2×2/1×4',
        'genat_2': '3+4+4=11',
        'genat_3': '1011/4 bits',
        'genpop_2': '3+2=5',
        'inv_check_1': 'Init ⇒ I',
        'inv_check_2': 'I(Q)∧T(Q,Q′)/⇒ I(Q′)',
        'inv_check_3': 'I ⇒ ¬bad',
        'inv_min_1': '(a∨b)∧c',
        'inv_min_2': 'a∨b/a∧c',
        'inv_ps_2': 'a∨b/c',
        'inv_ps_3': '2 clauses/3 literals',
        'leak2area_1': 'A=2/P=5',
        'leak2area_2': '2+0.1×5',
        'qvar_3': '∃a: 0∨b=b/∀a: 0∧b=0',
        'read_profile_2': 'NOR2 4',
        'print_exdc_3': 'I:O = 2:1/cube=2',
        'print_xcut_3': 'Max=3/3÷34≈8.82%',
        'reorder_3': 'bdd=29/29→29',
        'source_3': 'rw → rewrite',
        'super2_1': 'I=3/L=2',
        'super2_2': '28 → 16/496 → 63',
        'word_ps_3': 'PI=2/PO=1/FF=0',
        'write_blif_1': 'c,d,k/001 010/100 111',
        'write_blif_2': '001 1/010 1/…',
        'write_pla_2': '11 1',
        'pa_rw_3': 'rw 22.076/rf 22.796',
        'inv_print_1': 'q₀ ∨ ¬q₁',
        'inv_print_2': 'q₀=0/q₁=1',
        'inv_print_3': '0 ∨ 0=0',
        'backup_3': 'lev=4 → 7',
        'logic_3': 'nd=20/edge=40',
        'print_lib_3': 'A area/L leakage/D delay',
        'removepo_3': '0 mux/1 parity',
        'zeropo_3': '0 match/1 0/2 parity',
        'trim_3': 'I:O = 10:2',
        'word_ufar_3': 'x₁=x₂, y₁=y₂/⇒ z₁=z₂',
    }
    for key, value in records.items():
        fields = value.split('/')
        drawings[key] = table(*fields, active=len(fields)-1)
    return {'learnI_'+key:value for key,value in drawings.items()}
