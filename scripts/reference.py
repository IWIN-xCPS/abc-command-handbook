"""Build one reference page per canonical name per language, plus the live index."""
import argparse, html, io
from reference_runs import REF,entries
from options import *
from languages import add_switch
from diagrams import insert
from option_effects import correction, UNUSED
from sources import batch,tier,ADVANCED,PIN
BASE='https://github.com/berkeley-abc/abc/blob/'+PIN+'/'
index={r['name']:r for r in records('index')}
aliases={r['name']:r for r in records('aliases')}
guide={r['name']:r for r in entries()}
results=data('reference.json')
extended=data('advanced.json')
for n,s in extended.items():
    USAGE[n]={'query':n+' -/','response':s}
labels={}
for p in sorted(REF.glob('options-*.json')):
    labels.update(json.loads(p.read_text(encoding='utf8')))
def parts(name):
    for line in (REF/name).read_text(encoding='utf8').splitlines():
        if line.strip():yield line.split('~')
topics={k:v for k,*v in parts('topics.txt')}
notes={}
for path in sorted(REF.glob('notes-*.txt')):
    for n,zh,en in parts(path.name):
        assert zh and en and n not in notes,n
        notes[n]=(zh,en)
extras={(n,k):(arg,zh,en) for names,k,arg,zh,en in parts('extra-options.txt') for n in names.split()}
def link(n):
    return f'[\x60{n}\x60]({index[n]["id"]}.md)'
def table(s):
    return re.sub(r'<(?=[a-zA-Z])','&lt;',s).replace('|',r'\|').replace('\n',' ')
def state(n):
    if n in CORE or n in results:return 'tested'
    return 'conditional' if guide[n]['code'] else 'limited'
# Correct the help synopsis where it disagrees with this revision's parser.
SYNTAX={
    'read_lib':'[-SG float] [-M num] [-dnuvwmpash] [-X cell_name] <file> [file2]',
    '%collapse':'[-T module] [-crvh]',
    '&adv_sim_gen':'[-E num] [-O num] [-S num] [-i num] [-t float] [-F file] [-wvV]',
    '&brecover':'[-C num] [-keovh] <spec.aig>',
    '&dg':'[-h] [-f file]',
    '&satsyn':'[-N num] [-T num] [-afvh]',
    '&str_eco':'[-vsh] <patch.aig>',
    '&syn3':'[-vwh]', '&syn4':'[-vwh]',
    '&transduction':'[-T num] [-S num] [-I num] [-P num] [-R num] [-V num] [-tmnlh] [exdc.aig]',
    '&wlut':'[-vh] <file>',
    'atmap':'[-X num] [-Y num] [-A num] [-rvh] [GPC ...]',
    'aigaug':'[-s num] [-d file] [-zZh]',
    'blockpo':'[-F num] [-vh]',
    'bms_stop':'[-h] [file]',
    'cut':'[-K num] [-M num] [-tfdxyglzamjvosh]',
    'fxch':'[-N num] [-vwh]',
    'read_status':'[-h] <file>',
    'stime':'[-X num] [-capdh]',
    'supercl':'[-K num] [-N num] [-h]',
    'timescale':'[-T float] [-h]',
    'unfold2':'[-C num] [-P num] [-vh]',
    'write_book':'[-h] <file>', 'write_jsonc':'[-h] <file>',
}
VALUE_TYPE={('%collapse','T'):'module',('aigaug','s'):'num',('aigaug','d'):'file',
            ('mfs2','I'):'num',('power','X'):'num',('power','P'):'num',
            ('power','F'):'num',('stime','X'):'num',('&adv_sim_gen','t'):'float'}
BACKENDS={
    'write_book':('src/base/io/ioWriteBook.c','723-L765'),
    '&satsyn':('src/aig/gia/giaSatSyn.c','48-L52'),
    '&transduction':('src/aig/gia/giaTransduction.cpp','149-L166'),
    '&transtoch':('src/aig/gia/giaTranStoch.c',155),
    'supercl':('src/base/abci/abcLut.c',214),
    '|merge':('src/base/pla/plaMerge.c',44),
    '&trace':('src/map/if/ifTrace.c',34),
}
FRONTENDS={'%ufar':('src/opt/ufar/UfarCmd.cpp',157,192),
           'espresso':('src/misc/espresso/main.c',127,221)}

def frontend_options(n,lang):
    def t(zh,en):return zh if lang=='zh' else en
    defaults={}
    if n=='%ufar':
        for line in usage(n):
            if line.startswith('-'):
                key,rest=line.split(':',1)
                defaults[key.strip()]=split_hint(rest)[1]
        lead=t('先载入字级设计。带值选项如 `--timeout 3` 需要单独的参数，开关会翻转初始值。',
               'Load a word-level design first. Options such as `--timeout 3` take a separate argument. Toggles invert the initial setting.')
    else:
        lead=t('使用 Espresso 自己的参数解析器。`espresso -h` 会列出子命令与策略，部分子命令需要两个文件。横线表示帮助未列出初值。',
               'Espresso has its own parser. Run `espresso -h` for the subcommands and strategies. Some require two files. A dash means the help omits the default.')
    lines=[lead,'',t('| 参数 | 作用 | 帮助默认值 |','| Flag | Effect | Reported default |'),'| --- | --- | --- |']
    for name,key,zh,en in parts('frontend-options.txt'):
        if name!=n:continue
        val=defaults[key] if n=='%ufar' else '—'
        if lang=='zh':val={'yes':'是','no':'否','none':'无'}.get(val,val)
        lines.append(f'| `{key}` | {table(t(zh,en))} | {val} |')
    return '\n'.join(lines)

def opts(n,lang):
    z=lang=='zh'
    def t(a,b):return a if z else b
    h=HANDLERS[n]
    if index[n]['kind']=='script':
        return t('这是 `abc.rc` 中的命令序列。要改参数，展开后修改对应步骤，再逐条执行。','This sequence is defined in `abc.rc`. To change a parameter, expand it and edit the individual step before replaying.')
    if n in FRONTENDS:return frontend_options(n,lang)
    flags=help_flags(n)
    letters=h['options']
    order=list(dict.fromkeys(letters+list(flags)))
    if n in extended:order.append('/')
    lines=[]
    for k in order:
        arg,text,default=flags.get(k,('','',''))
        desc=labels[text] if text and z else text
        tag=''
        override=correction(n,k,lang)
        if override:
            desc=override
            if (n,k) in UNUSED:default=''
        elif (n,k) in extras:
            arg,zh,en=extras[n,k]
            desc=t(zh,en)
            if n=='pdr2' and k=='B':default='4'
        elif n=='help' and k=='d':
            desc=t('依次执行各命令的 `-h`，可能改变当前设计','Run each listed command with `-h`. This can change the current design')
        elif k=='/':
            desc=t('查看完整帮助','Show the extended help')
        elif k=='h' and n in ('read_profile','abcrc'):
            desc=t('实际跳到帮助分支。帮助中的这行文字有误','Jumps to usage despite the description printed in help')
        elif not text and k=='h':desc=t('显示用法','Show usage')
        elif not text:
            assert k not in h['cases'],(n,k)
            desc=t('选项串包含此字母，未见对应操作分支，避免使用','Listed in the parser string without a matching operation. Avoid this flag')
        if letters and k not in letters and k!='/':
            tag=t('**仅帮助列出**。','**Help only**. ')
        elif not letters:
            tag=t('帮助记录','Help entry')
            tag+=' · '
        elif not text and not override and k not in ('/','h'):
            tag=t('源码','Source')+' · '
        arg=VALUE_TYPE.get((n,k),arg)
        if n=='&odc' and k=='v':default=t('关（源码初值）','off (source)')
        if default and z:default={'yes':'是','no':'否','none':'无'}.get(default,default)
        if default:default=table(default)
        key='-'+k+(' '+arg if arg else '')
        lines.append('| `'+key.replace('|','/').replace('`','')+'` | '+tag+table(desc)+' | '+(default or '—')+' |')
    if not lines:
        return t('没有单独列出的短选项。','No short options are listed.')
    lead=''
    if n=='&odc':lead=t('`-v` 的默认值取自处理函数，帮助打印的整数不可靠。','The default for `-v` comes from the handler. The integer printed by help is unreliable.')
    return (lead+'\n\n' if lead else '')+t('| 参数 | 作用 | 帮助默认值 |','| Flag | Effect | Reported default |')+'\n| --- | --- | --- |\n'+'\n'.join(lines)

SCENES={
    'write_book':('阅读布局脚本时，用它识别 Bookshelf 文件的共同前缀。需要可靠导出时，请先保存设计，并在独立目录中检查输出。','Use this entry to identify the shared filename prefix in a placement script. Save your design and inspect any export in a separate directory.'),
 'print_status':('跑完 `sat`、`bmc` 或 `pdr`，想知道有没有找到反例时就用它。','Run it after `sat`, `bmc` or `pdr` to find out whether the solver found a counterexample.'),
 'help':('记不清命令怎么拼，或想看看有哪些操作可以选，先用 `help`。','Use `help` when you forget a command name or want to browse the available operations.'),
 'alias':('读到 `rwz` 这样的短名时，用 `alias rwz` 看它究竟执行了哪条命令。','When you see a shortcut such as `rwz` in a script, use `alias rwz` to see what it runs.'),
 'read_lib':('想估算标准单元映射后的面积或时延，先导入目标工艺的 Liberty 库。','Load the Liberty library for your target technology before estimating area or timing after standard-cell mapping.'),
 'read_lut':('目标器件上的查找表尺寸或延时不同时，用库文件告诉映射器有哪些选择。','Use a library file to tell the mapper which LUT sizes and delays your target supports.'),
 'satoko':('手里已有 DIMACS 格式的 CNF 文件，想直接判断约束有没有解时使用。','Use it to check whether the constraints in an existing DIMACS CNF file have a solution.'),
 'espresso':('真值表写成 PLA 后，想用更少的乘积项表达相同的输出函数时使用。','Use it to look for a smaller set of product terms for the same output functions in a PLA file.'),
 'history':('刚才哪一步改了电路？用它找回执行过的命令。','Use it to retrace the commands that led to the current circuit.'),
 'source':('经常重复同一段流程时，把命令逐行存进脚本，再用 `source` 读入。','If you often repeat the same steps, save them one per line in a script and run it with `source`.'),
 'read_truth':('只知道一个小函数的真值表时，可以直接建电路，省去编写网表的步骤。','Build a small circuit directly from its truth table without writing a netlist.'),
 '&transduction':('读优化脚本时，留意这一步是否真的产生了新图。','When reading an optimization script, check whether this step actually produced a new graph.'),
}
SCENES.update({n:(zh,en) for n,zh,en in parts('scenarios.txt')})
NEXT={'&satclp':'collapse','supercl':'if','&iiff':'&if','&if2old':'&if2','&satsyn':'&syn2','&reshape':'resub','&transtoch':'&transtoch2','minisat':'sat','minisimp':'satoko','test':'help','cascade':'lutcasdec2','aigaug':'rewrite','&cfs':'&sim','&gen':'&genadder','eco':'&str_eco','|test':'espresso'}

def page(n,lang):
    z=lang=='zh'
    def t(a,b):return a if z else b
    r=guide[n]
    ir=index[n]
    h=HANDLERS[n]
    group,why,why_en,warn,warn_en=topics[r['topic']]
    is_script=ir['kind']=='script'
    p=['# `'+n+'`',r[lang],t('## 何时用','## When to use')]
    context=[]
    for line in r['code'].splitlines():
        name=line.split()[0]
        if name==n:break
        if name in index:context.append(name)
    if n in notes:
        details=notes[n][int(not z)]
    else:details=''
    # Put the command-specific mechanism first in the principle section.
    synopsis=next((s.split(':',1)[-1].strip() for s in usage(n) if s.lower().startswith('usage')),None)
    if n in SCENES:
        p.append(t(*SCENES[n]))
    elif context:
        steps=' → '.join(link(k) for k in context)
        inputs={
            ('read','strash','&get'):t('本例先将电路转成与反相图（AIG），再送入 GIA 工作区。','The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.'),
            ('read','strash'):t('本例在普通工作区的与反相图（AIG）上操作。','The example works on an AND-inverter graph (AIG) in the ordinary workspace.'),
            ('read','strash','&get','&if'):t('本例先把电路映射到查找表（LUT），再使用映射结果。','The example maps the circuit to lookup tables (LUTs) first, then uses the mapping.'),
            ('read','strash','if'):t('本例使用普通工作区中已映射到查找表的网络。','The example uses a LUT-mapped network in the ordinary workspace.'),
            ('read','strash','bmc'):t('本例先用有界模型检查寻找反例。','The example starts with a bounded search for a counterexample.'),
        }
        if tuple(context) in inputs:p.append(inputs[tuple(context)])
        p.append(t('示例准备步骤','Before running the example')+' · '+steps)
    elif n in NEXT:
        p.append(t('想试试相近的操作，可以看 ','For a related task, see ')+link(NEXT[n])+t('。','.'))
    elif not is_script:
        # Keep a short purpose statement on pages with no setup sequence.
        zh,en=r['zh'],r['en']
        zh_head,stop,zh_tail=zh.partition('。')
        en_head,period,en_tail=en.partition('. ')
        if stop and period and zh_tail and en_tail and all(v.count('`')%2==0 for v in (zh_head,en_head)) and state(n)!='limited':
            p[1]=t(zh_head+'。',en_head+'.')
            p.append(t(zh_tail.strip(),en_tail.strip()))
        elif not ir['other_names'] and state(n)!='limited':
            p.append(why if z else why_en)
    if len(p)==3 and not ir['other_names'] and not is_script:
        p.append(t('查阅旧脚本时，用它来辨认这一步原本想做什么。','Use this entry to interpret the intent of a step in an older script.'))
    if ir['other_names']:
        short=[]
        for x in ir['other_names'].split():
            aa=aliases.get(x,{})
            short.append('`'+x+(' = '+aa['expansion'] if aa.get('kind')=='preset' else '')+'`')
        p.append(t('别名与简写','Aliases and shortcuts')+' · '+' · '.join(short))
    if is_script:
        p.append(t('在手册根目录启动 ABC。先输入 `source abc.rc` 加载脚本，再用 ','Start ABC in the handbook root. Enter `source abc.rc` to load the scripts, then run ')+'`alias '+n+'`'+t(' 查看它依次执行哪些命令。',' to inspect this sequence.'))
    elif n in SYNTAX:
        synopsis=n+' '+SYNTAX[n]
    elif synopsis and n in ('fold2','&rrr','&genlutcas'):
        synopsis=n+' '+(synopsis[synopsis.index('['):] if '[' in synopsis else ' '.join(synopsis.split()[1:]))
    p.append(t('## 快速上手','## Quick start'))
    if n in {'alias','unalias'}:
        p.append(t('在手册根目录启动 ABC，先输入 `source abc.rc` 加载示例用到的别名。','Start ABC in the handbook root and enter `source abc.rc` to load the aliases used below.'))
    if state(n)=='tested':
        if n in {'&mulfind3','&trace','|merge','|test'}:
            p.append(t('可以用下面的例子观察它返回的内容。','Use this example to see what the command returns.'))
        elif n in {'&semi','&speci'}:
            p.append(t('这个例子里没有足够的候选，搜索会提前结束。','The search stops early because too few candidates remain.'))
        p.append('```abc\n'+r['code']+'\n```')
        ev=results[n]
        files=ev['files']
        if files:p.append(t('生成文件','Output files')+' · '+' · '.join('`'+k+'`' for k in files))
        out=[l for l in ev['output'].splitlines() if l.strip() and not l.startswith(('======== ABC command line','Loading resource file'))]
        if out:
            block=out[:6] if len(out)<=6 else out[:3]+['…']+out[-2:]
            p.append(t('输出示例','Example output')+'\n\n```text\n'+'\n'.join(l if len(l)<190 else l[:185]+'…' for l in block)+'\n```')
    elif n=='read_fins':
        p.append(t('在当前目录创建 `faults.txt`，写入下面两行。','Create `faults.txt` in the working directory with these two lines.'))
        p.append('```text\n1 a SA0\n2 b SA1\n```')
        p.append(t('在 ABC 中读取电路和故障列表。','Read the design and the fault list in ABC.'))
        p.append('```text\n'+r['code']+'\n```')
        p.append(t('检查输出中是否有 `Finished reading 2 lines`。对映射后的网络，也可用 [`faultclasses -g`](faultclasses.md) 生成匹配的列表。',
                   'Look for `Finished reading 2 lines`. For a mapped network, [`faultclasses -g`](faultclasses.md) can generate a matching list.'))
        warn='旧列表会在读取前被清除。确认对象名与当前网络一致，并检查实际读入的行数。'
        warn_en='ABC discards the old list before reading the new one. Check the object names against the current network and verify the reported line count.'
    elif state(n)=='conditional':
        p.append(t('**用法示意**　请按你的设计和输入文件调整。','**Example syntax** · Adapt the inputs to your design.'))
        p.append('```text\n'+r['code']+'\n```')
    else:
        if n=='write_book':
            p.append(t('**仅供识别脚本。** `write_book floor` 会尝试写出以 `floor` 开头的布局文件。对同一份单门设计重复导出时，既出现过成功，也出现过断言失败。','**For reading existing scripts.** `write_book floor` tries to write placement files with the prefix `floor`. Repeated exports of the same single-gate circuit produced both successful runs and assertion failures.'))
        elif n in {'supercl','&satclp','&if2old','cascade','aigaug','&transtoch'}:
            p.append(t('这个命令可能导致 ABC 退出，请先保存设计并避免在当前会话试跑。','This command can stop ABC. Save your design and avoid trying it in your current session.'))
        else:
            p.append(t('这个入口暂时无法完成上述操作。','This entry cannot currently perform the operation.'))
    p.append(t('## 工作原理','## How it works'))
    if details:p.append(details)
    if is_script:p.append('```text\n'+aliases[n]['expansion'].replace('; ','\n')+'\n```')
    elif n not in BACKENDS and n not in {'|test','&mulfind3','read_fins'} and t(why,why_en) not in p:p.append(t(why,why_en))
    p.append(t('## 参数','## Options'))
    if synopsis and not is_script and state(n)!='limited':
        p.append('```text\n'+synopsis+'\n```')
    if n=='read_lib':
        p.append(t('只加载一个库时，给出一个文件名即可。第二个文件是可选的。','Pass one filename to load a single library. The second file is optional.'))
    if n=='help':
        warn='查命令列表时用 `help` 或 `help -a`。`help -d` 会逐条执行 `命令 -h`。例如，GIA 工作区已有电路时，[`&if -h`](gia-if.md) 会启动映射。请先保存设计。'
        warn_en='Use `help` or `help -a` to list commands. `help -d` runs each command with `-h`. For example, [`&if -h`](gia-if.md) starts mapping when the GIA workspace contains a circuit. Save your design first.'
    if n=='alias':
        warn='查询未定义的别名时，ABC 不显示任何内容。输入 `alias` 查看当前会话中的全部别名。'
        warn_en='Querying an undefined alias produces no output. Enter `alias` to list the aliases in the current session.'
    if n=='&write_truth':
        warn='先核对输入的排列顺序。可以用同一电路分别写出带 `-r` 和不带 `-r` 的文件，两份文件的位序相同。'
        warn_en='Check the input order first. Export the same circuit with and without `-r` to see that the bit order stays the same.'
    if n=='write_book':
        warn='失败时也可能留下六个文件。先看进程是否正常结束，再核对 `.pl` 中的端口与 `.nodes` 的声明。成功的单门示例中 `.wts` 也可能为空。'
        warn_en='A failed run can leave all six files behind. Check the exit status and compare the terminals in `.pl` with the declarations in `.nodes`. The `.wts` file can be empty even after a successful single-gate export.'
    if n=='orpos':
        warn='合并后只保留一个输出。`-c` 不是可用的选项，使用 `-x` 可将合并方式改为异或。'
        warn_en='Combining outputs leaves one output. The parser rejects `-c`. Use `-x` for an exclusive OR.'
    if n=='&divide':
        warn='示例会在输入文件旁写出两个分区文件。再次运行前请保存需要保留的分区。'
        warn_en='The two partitions are written beside the input. Save any previous partitions before running the example again.'
    if n=='faultclasses':
        warn='示例会写出 `examples/pilot_faults.txt`。若需保留之前的故障列表，请先另存。'
        warn_en='The example writes `examples/pilot_faults.txt`. Save any earlier fault list before running it again.'
    if n=='&sat3':
        warn='在这个三输出示例中，`&sat3 -i` 只给出一行 `Total`。用 `&sat3 -s` 才能分别看到输出 0、1、2 的结果。'
        warn_en='For this three-output example, `&sat3 -i` prints a single `Total`. Use `&sat3 -s` to see separate results for outputs 0, 1 and 2.'
    p.extend([opts(n,lang),t('## 易错点','## Pitfalls'),t(warn,warn_en)])
    p.append(t('## 源码与延伸阅读','## Source and further reading'))
    def url(label,path,line):
        return '['+label+']('+BASE+path+'#L'+str(line)+')'
    sources=[url(t('脚本定义','Script definition') if is_script else t('注册位置','Registration'),ir['source'],ir['line'])]
    if not is_script:sources.append(url('`'+h['handler']+'`',h['path'],h['start']))
    if n in FRONTENDS:
        path,parser,apply=FRONTENDS[n]
        sources.extend([url(t('参数解析','Option parser'),path,parser),url(t('参数处理','Option handling'),path,apply)])
    if n=='help':
        sources.append(url('`CmdCommandPrint`','src/base/cmd/cmdUtils.c',599))
    if n=='read_fins':
        sources.append(url('`Io_ReadFins`','src/base/abci/abcDetect.c',164))
    if n in BACKENDS:
        sources.append(url(t('后端与限制','Backend and limitations'),*BACKENDS[n]))
    p.append(' · '.join(sources))
    if h['calls']:
        p.append(t('处理函数中出现的符号','Symbols in the handler')+' · '+' · '.join(url('`'+k+'`',h['path'],ln) for k,ln in list(h['calls'].items())[:5]))
    steps=[]
    if is_script:
        for part in aliases[n]['expansion'].split('; '):
            first=part.split()[0]
            steps.append(aliases.get(first,{}).get('canonical',first))
    related=[k for k in dict.fromkeys(steps+group.split()+context) if k in index and k!=n]
    if n in {'|merge','|test'} and 'espresso' not in related:related.insert(0,'espresso')
    p.append(' · '.join([link(k) for k in related]+[t('[术语表](../glossary.md)','[Glossary](../glossary.md)')]))
    return insert(add_switch('\n\n'.join(p)+'\n',lang,ir['id']+'.md',True), ir['id'], lang)

def build(check):
    updated=0
    assert set(guide)==set(index)-set(CORE) and len(guide)==777
    assert set(results)=={n for n,r in guide.items() if not r['recipe'].startswith(('!','-'))}
    for n,run in results.items():assert run['code']==guide[n]['code'] and 'failed' not in run,n
    assert set(notes)==set(guide), sorted(set(guide)^set(notes))
    def save(path,s):
        nonlocal updated
        if path.exists() and path.read_text(encoding='utf8')==s:return
        if check:raise ValueError(f'Stale generated file {path.name}')
        path.parent.mkdir(exist_ok=True,parents=True)
        path.write_text(s,encoding='utf8',newline='\n')
        updated+=1
    buf=io.StringIO()
    out=csv.writer(buf,lineterminator='\n')
    out.writerow('name id group tier batch kind alternate_names verification examples registration implementation'.split())
    for n,ir in index.items():
        h=HANDLERS[n]
        ident=ir['id']
        if n in guide:
            for lang in ['zh','en']:save(ROOT/'docs'/lang/'commands'/(ident+'.md'),page(n,lang))
        out.writerow([n,ident,ir['group'],tier(ir),batch(ir),ir['kind'],ir['other_names'],state(n),2 if n in CORE else int(n in results),ir['source']+'#L'+ir['line'],h['path']+'#L'+str(h['start'])])
    save(ROOT/'data/catalog.csv',buf.getvalue())
    for lang in ('zh','en'):
        z=lang=='zh'
        doc=['# '+('ABC 命令手册' if z else 'ABC Command Handbook'),('[入门路线](paths.md) · [术语表](glossary.md) · [对照实验](experiments.md)' if z else '[Learning paths](paths.md) · [Glossary](glossary.md) · [Experiments](experiments.md)')]
        for g in ['Core']+sorted(set(r['group'] for r in index.values())):
            doc.append('## '+('核心命令' if z and g=='Core' else g))
            doc.append(' · '.join(link(n).replace('](','](commands/') for n,ir in index.items() if (n in CORE if g=='Core' else ir['group']==g)))
        save(ROOT/'docs'/lang/'index.md',add_switch('\n\n'.join(doc)+'\n',lang,'index.md'))
    print('827 canonical pages per language.',dict(Counter(state(n) for n in index)),updated,'updates')
if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check',action='store_true')
    build(parser.parse_args().check)
