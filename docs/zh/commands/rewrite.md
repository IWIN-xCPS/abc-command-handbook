# `rewrite`

[English](../../en/commands/rewrite.md)

用预先计算好的等价小电路替换 AIG 中的局部逻辑，优先减少整个网络里的与节点数。

![重用两个现成的与节点，净省两个节点](../figures/rewrite.svg)

## 何时用

[`strash`](strash.md) 已经合并了结构相同的节点，仍可能有功能相同、结构不同的逻辑。此时试 `rewrite`。它要求当前网络是结构哈希后的 AIG，且不含结构选择（choice）节点。加载 `abc.rc` 后，`rw` 等于 `rewrite`，`rwz` 等于 `rewrite -z`。

## 快速上手

```abc
read examples/pilot.blif
strash
print_stats
rewrite -v
print_stats
```

`Nodes rewritten` 统计改写了多少个节点，`Gain` 表示总共省下多少个节点。一次改写可能省下多个节点。对照前后的 `and` 与 `lev`，检查规模和深度。

再试一次允许零收益改写，随后用 [`balance`](balance.md) 重新配对。中间的统计可帮助区分两步的效果。

```abc
read examples/pilot.blif
strash
rewrite -z -v
print_stats
balance
print_stats
```

**本例实测。** 普通重写保留 20 个与节点、7 层。`rewrite -z` 让层数降到 6，随后 `balance` 降到 4，全程都是 20 个与节点。这里的 `Gain = 0` 只表示节点数没变。

### 对照实验

每列从同一份 `strash` 结果重新开始。读作 **与节点数 / AIG 层数**。最后一列先允许零收益替换，再做平衡。

| 电路 | `strash` | `rewrite` | `rewrite -z` | `-z` + `balance` |
| --- | --- | --- | --- | --- |
| `pilot` | 20 / 7 | 20 / 7 | 20 / 6 | 20 / 4 |
| `shared` | 5 / 2 | 3 / 2 | 3 / 2 | 3 / 2 |
| `adder8` | 72 / 18 | 65 / 18 | 65 / 18 | 65 / 18 |
| `mux16` | 45 / 8 | 45 / 8 | 45 / 8 | 45 / 8 |
| `i10` | 2675 / 50 | 2117 / 47 | 2074 / 48 | 2038 / 34 |

`shared.blif` 就是图中的三输出电路。`rewrite -v` 只改写了一个节点，五个与节点变成三个，层数不变。再看 `i10`，允许零收益替换比普通重写少 43 个与节点，却多一层。若有深度约束，试着接一次 `balance`，再与直接平衡的 2396 / 37 比较。

[术语速查](../glossary.md) · [实验方法与输入](../experiments.md)

## 工作原理

### 从一个输出开始，为什么要看其他输出

设四个输入 `a, b, c, d` 都在第 0 层。一个电路有三个输出。第一个输出由根节点 `r = (a ∧ b) ∧ (c ∧ d)` 驱动，另外两个输出分别需要 `u = a ∧ c` 和 `v = b ∧ d`。

把第一个输出改接成 `u ∧ v`，它仍然只在四个输入全为 1 时为 1。两种写法单独画出来都需要三个与门。**把另外两个输出放回图里，整个电路却可以从五个与门减到三个。** 下面分开判断功能是否相同、哪些节点能省，以及替换后是否来得及把信号送到输出。

### 第一步，沿四个边界信号核对功能

从 `r` 逆着连线回溯，选出一组能截住从各输入到 `r` 的所有路径的节点。这组节点构成一个割（cut），其中的节点称为叶节点。把叶节点当成局部电路的输入，就能分析 `r` 的功能，无需展开它们上游的电路。实际的叶节点也可以是中间信号。

在这个例子中，`{a, b, c, d}` 是一个四叶割。每个叶节点既连到旧树，又参与 `u` 或 `v`，所以各有两个扇出，能通过本版本的单扇出筛选。只保留旧树、删去另外两个输出，会同时改变共享机会和筛选结果。

四个二值输入有 `2⁴ = 16` 种组合，每个组合的输出占一位。令位号为 `a + 2b + 4c + 8d`，第 0 位对应全 0。旧根与新根都只有第 15 位为 1，真值表均为 `0x8000`。对所有边界取值都相同，意味着无论上游实际能产生哪些取值，替换都能保持这个输出的功能。

### 第二步，从真值表找到可试的结构

四变量布尔函数有 `2¹⁶ = 65,536` 种。允许**输入取反、输入重排、输出取反**这三类变换后，它们归入 222 个 NPN 等价类。ABC 用预计算的表查类号、输入顺序和取反标记，再从该类的子图库提取候选。回接到实际叶节点时，必须按记录恢复顺序和极性。仅仅同属一个类，还不能把两条信号直接互换。

拿 `0x8000` 来说，把四个输入都取反，就得到只有第 0 位为 1 的规范代表 `0x0001`。库中这个代表可以用不同配对实现。恢复输入极性之后，其中两种正是 `(a ∧ b) ∧ (c ∧ d)` 与 `(a ∧ c) ∧ (b ∧ d)`。哪一种值得采用，要看当前网络已经算出了哪些信号。

### 第三步，手算净收益

令 `x = a ∧ b`，`y = c ∧ d`。假设 `x`、`y` 只供 `r` 使用，且网络里还没有 `u ∧ v` 这个节点。

1. **可删多少。** 暂时撤去旧根对输入的引用。`x` 和 `y` 的引用数都降为零，连同 `r` 共可删三个与节点。ABC 计算的是以割叶为边界的最大无扇出锥（MFFC），即根被替换后失去全部用途的那部分逻辑。计数结束再恢复引用。
2. **需要补多少。** 对候选结构逐个查 AIG 哈希表。`u`、`v` 在锥外且仍有用途，直接复用，只需补一个 `u ∧ v`。若候选又用到刚才标记为可删的节点，必须把它计回成本，避免重复计算节省。
3. **全图核算。** 预计净收益 `gain = 可删节点数 − 需补节点数 = 3 − 1 = 2`。原来有 `x, y, r, u, v` 五个与节点，最后只需 `u, v, u ∧ v` 三个，深度始终为 2。

保持候选相同，只改动旧节点的外部用途，再算一次。

| 其他逻辑还需要 | 可删节点 | 需补节点数 | 净收益 | 通过收益检查的条件 |
|---|---|---|---|---|
| `x`、`y` 都不需要 | `r, x, y` | 1 | 2 | 默认即可 |
| 还需要 `x` | `r, y` | 1 | 1 | 默认即可 |
| 同时需要 `x` 和 `y` | `r` | 1 | 0 | 需开启 `-z` |

这些数字是针对图中一个候选的手算值。`rewrite -v` 输出的 `Gain` 则是整轮处理前后的实际节点数之差。

### 第四步，检查层级预算

默认情况下，ABC 会从输出向前推算每个节点允许的最晚层级。设整张图深度上限为 `D`，从目标根到输出的最长路径还要经过 `k` 个与门，那么新根最晚要在第 `D − k` 层就绪。

例如 `D = 7`、`k = 3` 时，根的预算是第 4 层。若旧根在第 3 层，改成第 4 层仍可接受。第 5 层的方案即使更省节点，也会被默认的层级检查淘汰。`-l` 放宽层级限制，`-z` 放宽收益要求。两者独立，单用 `-z` 仍然要过层级检查。

### 何时值得尝试零收益替换

先用普通 `rewrite` 争取直接收益。若收益已经很小，后面还准备继续优化，可以尝试 `rewrite -z`。上表最后一行里，换一种接法可以让 `u ∧ v` 出现在图中，后续其他节点就有机会复用它。`-z` 允许打平，仍拒绝负收益，也不会保证下一步一定能省节点。

| 观察到的问题 | 下一步 | 判断依据 |
|---|---|---|
| 逻辑链太深 | [`balance`](balance.md) | 优先调整与门树的结合顺序，比较 `lev`。 |
| 四叶割难以覆盖重复的公共因子 | [`refactor`](refactor.md) | 在更大的局部输入范围内重新提取因子。 |
| 附近已有可组合的中间结果 | [`resub`](resub.md) | 直接搜索可复用的信号及其小规模组合。 |
| 想看打平的改写能否帮助后续步骤 | [`resyn2`](resyn2.md) 或控制变量对照 | 用同一份输入、相同的后续步骤，只改变 `-z`，最后比较 `and`、`lev` 并用 [`cec`](cec.md) 验证。 |

**搜索边界。** 此版割管理器每个节点最多保留 250 个割，重写时只评估恰有四个叶节点且通过筛选的割。一次扫描还会跳过标为持久的节点和扇出大于 1000 的节点。每个目标只在当前能看到的候选中挑净收益最大的可行解。前一次改写会改变下一次看到的网络，因此一轮没有收益仍可能存在其他简化方式。若最终关注 FPGA 的查找表数量，需在相同 [`if`](if.md) 映射设置下比较结果。

## 参数

常规用法为 `rewrite [-lzvwh]`，独立的预计算入口为 `rewrite -x`。布尔开关每出现一次就翻转一次。

| 参数 | 默认 | 作用 |
|---|---|---|
| `-l` | 层级约束开启 | 指定一次会解除约束，逻辑深度可能增加。 |
| `-z` | 关 | 接受净节省为零的改写，为后续优化改变结构。 |
| `-v` | 关 | 打印割、候选子图、改写数、收益和耗时。 |
| `-w` | 关 | 输出更细的子图统计。 |
| `-h` | — | 显示用法。 |
| `-x` | 关 | 未列在帮助中。预计算子图库，在当前目录写入或覆盖 `npn4_aig_array.txt` 后返回，跳过网络改写。 |

## 易错点

- 小电路可能没有合格的四叶割。即使有，若其中超过两个叶节点各自只有一个扇出，此版本也会跳过。可试用 [`refactor`](refactor.md) 重新提取公因子。
- `-z` 允许改写后节点数持平。若想判断它是否有帮助，请比较后续整个优化序列的结果。
- 源码中有 `case 'p'`，但选项解析串不包含 `p`，因此 `-p` 不可用。

## 源码与延伸阅读

### 从命令入口跟到网络更新

1. **进入重写器。** [`Abc_InitRewrite`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L101-L109) 注册命令。[`Abc_CommandRewrite`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L893-L993) 解析开关、检查网络类型与结构选择，备份网络后调用 [`Abc_NtkRewrite`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcRewrite.c#L61-L102)。注意入口和实现分别在 `abcc` 和 `abci` 目录，文件都叫 `abcRewrite.c`。
2. **准备库。** [`Rwr_ManStart(0)`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/rwr/rwrMan.c#L47-L95) 取得分解管理器的查找表。初始化时，[`Dec_ManStart`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/bool/dec/decMan.c#L45-L56) 调用 [`Extra_Truth4VarNPN`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/misc/extra/extraUtilMisc.c#L643-L716) 构造类号、置换与极性映射。[`Rwr_ManLoadFromArray`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/rwr/rwrUtil.c#L472-L503) 还原内置子图，[`Rwr_ManPreprocess`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/rwr/rwrDec.c#L49-L77) 将候选按类分组，生成可评估的分解图。
3. **枚举与筛选。** [`Abc_NtkStartCutManForRewrite`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcRewrite.c#L210-L234) 设置割大小和数量上限。[`Rwr_NodeRewrite`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/rwr/rwrEva.c#L75-L130) 调用 [`Abc_NodeGetCutsRecursive`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcCut.c#L405-L412) 获取割，筛掉较小的割和共享机会少的割，按查表结果排列叶节点。
4. **估算可删节点与候选成本。** [保护割叶](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/rwr/rwrEva.c#L139-L169) 后，[`Abc_NodeMffcLabelAig`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abc/abcRefs.c#L100-L156) 临时减少并恢复引用，保留可删节点的标记。[`Rwr_CutEvaluate`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/rwr/rwrEva.c#L254-L282) 遍历同类候选，调用 [`Dec_GraphToNetworkCount`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/bool/dec/decAbc.c#L167-L225) 查重并检查节点数和层级上限，随后[记录最大净收益](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/rwr/rwrEva.c#L320-L340)。
5. **应用替换。** [`Abc_NtkRewrite` 的主循环](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcRewrite.c#L107-L147) 检查收益和 `-z`，还原输出极性。[`Dec_GraphUpdateNetwork`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/bool/dec/decAbc.c#L240-L255) 创建新结构，调用 [`Abc_AigReplace`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abc/abcAig.c#L850-L874) 更新连接，并按需更新正反向层级。[`Rwr_ManPrintStats`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/rwr/rwrMan.c#L143-L156) 给出整轮统计。

### 两处值得动手核对的细节

- **在库中找到交叉配对。** [数组第 124 行](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/rwr/rwrUtil.c#L124) 的 `0x0070,0x001a` 是一对编码。按上面的加载函数解码，首项右移两位得 28，次项右移一位得 13。这两个编号在[数组起始部分](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/rwr/rwrUtil.c#L50-L57) 分别对应 `¬d ∧ ¬b` 和 `¬c ∧ ¬a`。在四个输入都取反的接法下，得出的正是 `(b ∧ d) ∧ (a ∧ c)`。
- **把层级公式对应到代码。** [`Abc_NtkStartReverseLevels`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcTiming.c#L1368-L1382) 记录初始深度，重写器传入的允许增量为 0。[`Abc_ObjRequiredLevel`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcTiming.c#L1284-L1313) 计算 `D + 1 − LevelR`。反向层级把根自身也算一层，所以 `LevelR = k + 1`，正好得到 `D − k`。

### 论文与预计算入口

Alan Mishchenko、Satrajit Chatterjee 和 Robert Brayton 的 [DAG-Aware AIG Rewriting: A Fresh Look at Combinational Logic Synthesis](https://people.eecs.berkeley.edu/~alanmi/publications/2006/dac06_rwr.pdf)（[DAC 2006](https://doi.org/10.1145/1146909.1147048)）在图 1 给出算法，图 2 和图 3 展示共享如何影响候选选择。论文用三输入函数帮助读者看图，本版本对实际割的四叶限制以源码为准。

普通运行直接读取内置数组。单独指定 `-x` 时，[`Rwr_Precompute`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/rwr/rwrMan.c#L310-L315) 走预计算分支，[`Rwr_ManWriteToArray`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/rwr/rwrUtil.c#L426-L441) 会在当前目录写出文件。
