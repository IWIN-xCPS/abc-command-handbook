"""Deterministic SVG illustrations for Markdown and the interactive reader."""
import html,json
from catalog import ROOT

INK='#142f4b'
BLUE='#1455bb'
TEAL='#007261'
ROSE='#a64127'
GREY='#506d85'
FAINT='#dae5f1'
SKY='#e5efff'
MINT='#d8f4ed'

class Figure:
    def __init__(self,lang,title,en,h=211):
        self.lang=lang
        self.items=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 {h}" role="img" font-family="Segoe UI,Microsoft YaHei,PingFang SC,sans-serif">',
                    f'<title>{html.escape(self.t(title,en))}</title>',
                    f'<rect width="640" height="{h}" rx="9" fill="#f4f8fd"/>']
    def t(self,c,e):return c if self.lang=='zh' else e
    def add(self,s):self.items.append(s)
    def text(self,x,y,s,color=INK,size=17,weight=550,anchor='middle'):
        self.add(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-weight="{weight}" fill="{color}" font-size="{size}">{html.escape(str(s))}</text>')
    def line(self,d,c='#718ca7',w=2,dash=''):
        self.add(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="{dash or "none"}"/>')
    def dot(self,x,y,color=BLUE,r=4):
        self.add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{color}"/>')
    def box(self,x,y,w,h,label,c=BLUE,bg='#fff',size=17):
        self.add(f'<rect x="{x-w/2}" y="{y-h/2}" width="{w}" height="{h}" rx="7" stroke="{c}" stroke-width="1.7" fill="{bg}"/>')
        self.text(x,y+size*.33,label,c,size,650)
    def done(self):return '\n'.join(self.items+['</svg>'])

def rewrite(lang,n):
    f=Figure(lang,'共享子图如何改变重写收益','Sharing and rewrite gain',227)
    f.line('M315 30V184',FAINT)
    for j,(x,pair) in enumerate([(12,('a ∧ b','c ∧ d')),(335,('a ∧ c','b ∧ d'))]):
        f.text(x+140,29,f.t('候选结构','Candidate') if j else f.t('原始结构','Original'),INK,18,700)
        f.line(f'M{x+121} 73H{x+154}V99H{x+187} M{x+121} 143H{x+154}V117H{x+187} M{x+255} 108h23')
        for i,l in enumerate(pair):
            y=73+i*70
            shared=j==1 and i<n
            c=TEAL if shared else (BLUE if j else ROSE)
            f.box(x+76,y,90,38,l,c,MINT if shared else '#fff')
            f.text(x+76,y+38,f.t('复用','reused') if shared else f.t('新增','new') if j else f.t('可删除','removable'),c,14)
        f.box(x+221,108,68,38,'∧',BLUE if j else ROSE,'#fff',22)
        f.text(x+289,114,'r')
        f.text(x+220,155,f.t('新增','new') if j else f.t('可删除','removable'),BLUE if j else ROSE,14)
    f.text(320,211,f.t(f'净节省 = 3 − {3-n} = {n} 个与节点',f'Gain = 3 − {3-n} = {n} AND'+('' if n==1 else 's')),TEAL,18,700)
    return f.done()

def dch(lang,merge):
    f=Figure(lang,'等价类中的两个实现','Two implementations in an equivalence class',215)
    f.text(28,28,f.t('两种结合顺序','Two associations'),INK,17,650,'start')
    f.line('M126 70H178 M126 146H178')
    for i,(inputs,eq) in enumerate([('a ∧ b','(a ∧ b) ∧ c'),('b ∧ c','a ∧ (b ∧ c)')]):
        y=70+76*i;c=GREY if merge and i else TEAL if i else BLUE
        f.box(77,y,98,40,inputs,c)
        f.box(247,y,138,40,eq,c,MINT if not merge and i else SKY if not i else '#edf0f4')
        f.text(152,y-10,'∧ a' if i else '∧ c',GREY,15)
    f.line('M247 91V125',GREY,1.7,'4 5')
    f.text(270,114,'≡',GREY,21,600)
    f.line('M316 70H370V108H421',BLUE,2)
    if not merge:
        f.line('M316 146H370V108',TEAL,2)
    else:
        f.line('M320 146h20 M333 139l14 14 M333 153l14 -14',ROSE)
    f.box(518,108,194,54,f.t('仅保留代表','One representative') if merge else f.t('保留两种候选','Both candidates'),BLUE,'#fff',17)
    f.text(514,57,'&dch -e' if merge else '&dch',BLUE,19,700)
    f.text(320,199,f.t('已证明等价 · 合并示意，代表仅为示例','Proven equal · one illustrative representative') if merge else f.t('已证明等价 · 映射器再选实现','Proven equal · the mapper can choose later'),GREY,16)
    return f.done()

def lut(lang,k):
    f=Figure(lang,'四个输入的 LUT 覆盖','Covering a four-input AND',207)
    t=f.t
    f.text(30,31,f'K = {k}',BLUE,21,700,'start')
    f.text(320,31,'z = (a ∧ b) ∧ (c ∧ d)',INK,19,650)
    for i in range(4):
        y=61+34*i
        f.text(46,y+6,'abcd'[i],INK,18)
        f.dot(68,y,BLUE,3)
    if k==4:
        for i in range(4):f.line(f'M68 {61+i*34}H222')
        f.box(313,112,182,132,'LUT 1',BLUE,SKY,20)
        f.line('M404 112H564')
    else:
        for i in range(2):
            y=78+68*i
            if i==1 and k==3:
                f.line('M68 129H310V112H370 M68 163H331V138H370')
                continue
            f.line(f'M68 {y-17}H150 M68 {y+17}H150')
            f.box(204,y,108,54,f'LUT {i+1}',TEAL,MINT)
            f.line(f'M258 {y}H305V{94+i*36}H370' if k==2 else 'M258 78H336V86H370')
        f.box(427,112,114,98,f'LUT {3 if k==2 else 2}',BLUE,SKY)
        f.line('M484 112H564')
    f.text(586,118,'z',INK,19,700)
    f.text(320,198,t(f'{5-k} 个 LUT · {1 if k==4 else 2} 层',f'{5-k} LUT'+('s' if k<4 else '')+(' · 1 level' if k==4 else ' · 2 levels')),GREY,16)
    return f.done()

def cec(lang,state):
    a,b=divmod(state,2)
    x,y=a&b,a|b;z=x^y
    f=Figure(lang,'与门和或门的异或比较','Miter comparing AND and OR')
    f.text(34,33,f'a = {a}    b = {b}',INK,19,650,'start')
    for i,(op,v) in enumerate([('∧',x),('∨',y)]):
        line=75+74*i
        f.text(40,line+6,'a, b',GREY,17)
        f.line(f'M69 {line}H115M229 {line}H313V{98+i*28}H367')
        f.box(172,line,114,46,f'a {op} b',BLUE,SKY,20)
        f.text(269,line-10,v,BLUE,19,700)
    f.line('M463 112H528')
    f.box(415,112,96,57,'XOR',INK,'#fff')
    f.box(566,112,76,46,f'm = {z}',ROSE if z else TEAL,'#fff')
    f.text(323,197,f.t('输出不同，这组输入就是反例','Mismatch · this input is a counterexample') if z else f.t('仅此输入一致，还需检查其他输入','This input agrees · other inputs still matter'),ROSE if z else TEAL,17,650)
    return f.done()

def trace(lang,stats):
    f=Figure(lang,'十步优化的与节点数和逻辑深度','AND count and depth over ten passes',247)
    for field,y,label,c in [('and',36,'AND',BLUE),('lev',136,f.t('层数','Depth'),TEAL)]:
        values=[row[field] for row in stats]
        lo,hi=min(values),max(values)
        f.text(13,y+22,label,c,16,650,'start')
        f.text(13,y+45,f'{values[0]}→{values[-1]}',INK,14,600,'start')
        f.line(f'M118 {y+55}H612',FAINT,1)
        points=[(118+49*i,round(y+55*(hi-v)/(hi-lo)) if hi!=lo else y+29) for i,v in enumerate(values)]
        f.line('M'+' L'.join(f'{x} {v}' for x,v in points),c,2.6)
        for i,(x,v) in enumerate(points):
            f.dot(x,v,c,4)
            if i in (0,3,6,10):f.text(x,v-10,values[i],c,14,650)
    for i in range(11):f.text(118+49*i,230,i,GREY,15)
    f.text(13,230,f.t('步骤','Pass'),GREY,15,600,'start')
    return f.done()

def assets(data,save=False):
    result={}
    for lang in ('zh','en'):
        items={'rewrite':{i:rewrite(lang,i) for i in [2,1,0]},
               'gia-dch':{i:dch(lang,i) for i in [0,1]},
               'gia-if':{i:lut(lang,i) for i in [3,2,4]},
               'cec':{i:cec(lang,i) for i in [2,0,1,3]},
               'resyn2':{d:trace(lang,next(r for r in data['runs'] if r['design']==d and r['case']=='trace')['stats'])
                         for d in ['i10','pilot','shared','adder8','mux16']}}
        if save:
            dest=ROOT/'docs'/lang/'figures'
            dest.mkdir(exist_ok=True,parents=True)
            for name,states in items.items():
                (dest/(name+'.svg')).write_text(next(iter(states.values()))+'\n',encoding='utf-8',newline='\n')
        result[lang]=items
    return result
if __name__=='__main__':
    assets(json.loads((ROOT/'data/evidence/experiments.json').read_text(encoding='utf8')),True)
