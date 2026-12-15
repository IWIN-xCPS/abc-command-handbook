"""Build and verify the measurement tables embedded in the five bilingual guides."""
import json
from catalog import ROOT, PIN
from illustrations import assets
import argparse, csv
from xml.etree import ElementTree

def compare(data,lang,key):
    def t(a,b):return a if lang=='zh' else b
    by_key={(r['design'],r['case']):r for r in data['runs']}
    circuit=t('电路','Design')
    title=t('### 对照实验','### Controlled comparison')
    terms=t('[术语速查](../glossary.md) · [实验方法与输入](../experiments.md)','[Glossary](../glossary.md) · [Method and inputs](../experiments.md)')
    def grid(head,body):
        row=lambda fields:'| '+' | '.join(map(str,fields))+' |'
        return '\n'.join([row(head),row(['---']*len(head)),*map(row,body)])
    def pair(d,case):
        r=by_key[d,case]
        if r['family']=='AIG':
            v=r['stats'][-1]
            return f"{v['and']} / {v['lev']}"
        v=r['mapping'][0]
        return f"{v['lut']} / {v['lev']}"
    def matrix(names,cases):
        return grid([circuit]+names,[[f'`{d}`']+[pair(d,c) if c!='ch' else by_key[d,'choice4']['stats'][0].get('ch',0) for c in cases] for d in data['designs']])
    if key=='rewrite':
        intro=t('每列从同一份 `strash` 结果重新开始。读作 **与节点数 / AIG 层数**。最后一列先允许零收益替换，再做平衡。',
                'Each column starts from the same `strash` result. Read **AND count / AIG levels**. The last column allows zero-gain changes before balancing.')
        table=matrix(['`strash`','`rewrite`','`rewrite -z`','`-z` + `balance`'],['base','rw','rwz','rwz_b'])
        note=t('`shared.blif` 就是图中的三输出电路。`rewrite -v` 只改写了一个节点，五个与节点变成三个，层数不变。再看 `i10`，允许零收益替换比普通重写少 43 个与节点，却多一层。若有深度约束，试着接一次 `balance`，再与直接平衡的 2396 / 37 比较。',
               'The three-output example is `shared.blif`. With `rewrite -v`, one rewrite cuts five ANDs to three at unchanged depth. On `i10`, allowing zero gain saves 43 more ANDs than plain rewriting but costs one level. For a depth target, try a following `balance` and compare with 2396 / 37 from balancing alone.')
    elif key=='gia-dch':
        intro=t('固定 `&if -K 4`，只改变映射前的一步。`ch` 取自默认 `&dch` 后的 `&ps`。其余数对读作 **LUT 数 / LUT 层数**。',
                'Keep `&if -K 4` fixed and vary the preceding pass. `ch` is the field printed by `&ps` after default `&dch`. Pairs are **LUT count / LUT levels**.')
        table=matrix([t('直接映射','Direct'),'`ch`','`&dch`','`&dch -e`'],['direct4','ch','choice4','merge4'])
        note=t('`i10` 保留备选时有 4251 个与节点，直接合并后只有 2249 个。映射后前者反而少 52 个 LUT、少 5 层。再看 `adder8`，有 16 个选择也没改变最终指标。如果器件只支持三输入 LUT，`pilot` 上保留选择会把 8 / 4 变为 9 / 3，需要权衡面积与深度。',
               'On `i10`, keeping choices leaves 4251 ANDs versus 2249 after merging. Once mapped, the former uses 52 fewer LUTs and five fewer levels. On `adder8`, 16 choices leave both metrics unchanged. With three-input LUTs on `pilot`, choices trade 8 / 4 for 9 / 3. Decide which resource matters more.')
    elif key=='gia-if':
        intro=t('都从 `strash` 后直接 `&get`，不生成结构选择。各格为 **LUT 数 / LUT 层数**。末两列分别单独改变四输入映射的面积目标和每个节点保留的割数。',
                'Each run goes from `strash` to `&get` without choices. Read **LUT count / LUT levels**. The last two columns vary one setting at K = 4, the area objective or the cut limit.')
        table=matrix(['K = 3','K = 4','K = 6','K = 4 `-a`','K = 4 `-C 4`'],['direct3','direct4','direct6','area4','cuts4'])
        note=t('假设 `i10` 只能用四输入 LUT，深度上限是 17 层。`-a` 省了 20 个 LUT，但超出预算 9 层。`-C 4` 保持在 17 层，却多用 5 个 LUT。下一次可保持 K 不变，先运行 [`&dch`](gia-dch.md)，这个实验得到 742 / 12。只有目标器件允许更宽 LUT 时，才考虑 K = 6。',
               'Suppose `i10` is limited to four-input LUTs and 17 levels. `-a` saves 20 LUTs but exceeds the budget by nine levels. `-C 4` stays at 17 but needs five more LUTs. Try [`&dch`](gia-dch.md) first at the same K. That run gives 742 / 12. Consider K = 6 only if the target supports wider LUTs.')
    elif key=='resyn2':
        intro=t('每格为 **与节点数 / AIG 层数**。第二个实验把第 6、8、9 步的 `-z` 一起去掉，十条命令顺序保持不变。最后一列连续执行两次标准脚本。',
                'Read **AND count / AIG levels**. The second experiment removes `-z` from passes 6, 8 and 9 together while preserving the ten commands and their order. The final column runs the standard script twice in succession.')
        table=matrix(['`strash`',t('去掉三处 `-z`','No `-z`'),'`resyn2`',t('连续两次','Two runs')],['base','nozero','resyn2','twice'])
        note=t('在 `i10` 上，保留三处 `-z` 最终少了 92 个与节点，深度同为 32。这个差值只能归因于三处设置的合计影响。再跑一轮只少了 25 个节点。若最终目标是 FPGA，还要比较映射结果。`pilot` 的 AIG 少了一个与节点，经 `&if -K 4` 映射却从 7 个 LUT、3 层变为 9 个 LUT、2 层。',
               'On `i10`, keeping all three `-z` flags saves 92 ANDs at depth 32. The comparison measures their combined effect. A second run saves another 25 ANDs. For an FPGA, compare mapped results too. The `pilot` AIG loses one AND, yet `&if -K 4` changes from seven LUTs in three levels to nine LUTs in two levels.')
    else:
        assert key=='cec'
        intro=t('每次在新会话中直接比较两个 BLIF 文件。前三组只变动逻辑或证明方式，后两组只变动端口对应规则。',
                'Each run compares two BLIF files in a fresh session. The first three vary the logic or proof engine. The last two change only the port correspondence.')
        notes=[t('相同文件','Identical files'),'a = 1, b = 0','a = 1, b = 0',t('按信号名对齐','Match names'),t('第一位 1，第二位 0','First bit 1, second bit 0')]
        rows=[]
        for c,detail in zip(['same','logic','sat','names','order'],notes):
            r=by_key['gates',c]
            rows.append(['`'+r['script'].split('; ')[1]+'`',t('等价','Equivalent') if r['verdict']=='equivalent' else t('不等价','Mismatch'),detail])
        table=grid([t('命令','Command'),t('实测','Result'),t('核对要点','Witness or reason')],rows)
        note=t('`left` 与 `swapped` 都计算 `y = a ∧ ¬b`，后者把输入声明从 `a b` 换成 `b a`。按位置喂入 `1 0`，左边读成 `a=1, b=0`，右边却读成 `b=1, a=0`。在调试内部逻辑前，先检查两侧的输入和输出分别如何配对。',
               'Both `left` and `swapped` implement `y = a ∧ ¬b`. The latter declares `b a` in place of `a b`. With positional input `1 0`, the left side sees `a=1, b=0` and the right side sees `b=1, a=0`. Check both input and output bindings before debugging internal logic.')
    if key=='resyn2':
        normal=by_key['i10','trace']['stats']
        alternate=by_key['i10','nozero']['stats']
        assert normal[:6]==alternate[:6]
        labelled=[t('步','Step'),t('标准步骤','Standard pass'),'`resyn2`',t('去掉 `-z`','No `-z`'),t('少用的 AND','ANDs saved')]
        pairs=[]
        for i,(s,v,w) in enumerate(zip(['strash']+data['steps'],normal,alternate)):
            pairs.append([i,'`'+s+'`',f"{v['and']} / {v['lev']}",f"{w['and']} / {w['lev']}",w['and']-v['and']])
        note+='\n\n'+t('**追踪 i10 的十步变化。** 对照组只删除标准步骤中的 `-z`。最右列是同一步的对照组与节点数减去标准组与节点数。',
            '**Trace all ten passes on i10.** The control removes only `-z` from the standard passes. The last column subtracts the standard AND count from the control at the same step.')
        note+='\n\n'+grid(labelled,pairs)
        note+='\n\n'+t('第 6 步之前两组完全一致。第 6 步从同一个起点 1943 出发，普通重写省下 7 个节点，允许零收益替换的重写省下 71 个。两组从这里开始处理不同的网络。因此第 9 步结束时的差距不能直接当成第 9 步单独贡献的收益。',
            'Both runs reach 1943 ANDs before pass 6. Plain rewriting then saves 7 ANDs, while rewriting with zero-gain moves enabled saves 71. The passes that follow operate on different graphs. The gap at the end of pass 9 cannot measure the effect of pass 9 alone.')
    return '\n\n'.join([title,intro,table,note,terms])

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--write',action='store_true',help='Refresh the comparison sections in both languages')
    args=p.parse_args()
    data=json.loads((ROOT/'data/evidence/experiments.json').read_text(encoding='utf8'))
    assert data['abc']==PIN and len(data['runs'])==105
    assert {r['case'] for r in data['runs'] if r['verdict']=='NOT EQUIVALENT'}=={'logic','sat','order'}
    with (ROOT/'data/evidence/measurements.csv').open(encoding='utf-8-sig') as f:
        rows=list(csv.DictReader(f))
    assert len(rows)==205
    seen=set()
    for r in data['runs']:
        item=(r['design'],r['case'])
        assert item not in seen
        seen.add(item)
        records=[v for v in rows if (v['design'],v['case'])==item]
        trace=r['case'] in ('trace','nozero')
        assert len(records)==(11 if trace else 1)
        for i,v in enumerate(records):
            assert v['verdict']==r['verdict'] and v['family']==r['family']
            if r['family']=='CEC':
                continue
            stats=r['stats'][i if trace else 0 if r['family']=='LUT' else -1]
            assert (int(v['and_count']),int(v['aig_depth']))==(stats['and'],stats['lev'])
            if r['family']=='LUT':
                m=r['mapping'][0]
                assert (int(v['luts']),int(v['lut_depth']))==(m['lut'],m['lev'])
                assert v['choices']==str(stats.get('ch',''))
            if trace:
                assert i==int(v['step'])
                stage=(['strash']+data['steps'])[i]
                assert v['stage']==(stage.replace(' -z','') if r['case']=='nozero' else stage)
    alt={'rewrite':('重用两个现成的与节点，净省两个节点','Reusing two ANDs saves two nodes'),
         'gia-dch':('两个等价实现供映射器选择','Two equivalent implementations for the mapper'),
         'gia-if':('用两个三输入 LUT 实现四输入与','A four-input AND using two three-input LUTs'),
         'cec':('输入为 1 和 0 时与门和或门输出不等','AND and OR disagree at inputs 1 and 0'),
         'resyn2':('i10 实测，十步前后的与节点数和逻辑深度','Measured AND count and depth across ten passes on i10')}
    for lang,views in assets(data).items():
        for k,states in views.items():
            for svg in states.values():
                ElementTree.fromstring(svg)
            base=ROOT/'docs'/lang
            assert (base/f'figures/{k}.svg').read_text(encoding='utf8').strip()==next(iter(states.values()))
            path=base/f'commands/{k}.md'
            md=path.read_text(encoding='utf8')
            fig=f'![{alt[k][lang=="en"]}](../figures/{k}.svg)'
            first='## 何时用' if lang=='zh' else '## When to use'
            end='## 工作原理' if lang=='zh' else '## How it works'
            expected=compare(data,lang,k)
            if args.write:
                if fig not in md:
                    md=md.replace(first,fig+'\n\n'+first)
                before,after=md.split('\n'+end+'\n')
                before=before.split('\n'+expected.splitlines()[0]+'\n')[0]
                md=before.rstrip()+'\n\n'+expected+'\n\n'+end+'\n'+after
                path.write_text(md,encoding='utf8',newline='\n')
            assert md.count(fig)==md.count(expected)==1,path
    print('Checked 10 comparison sections and all bilingual SVG states.')
