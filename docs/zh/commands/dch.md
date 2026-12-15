# `dch`

[English](../../en/commands/dch.md)

为当前 AIG 保留同一逻辑函数的多种实现，让后续映射器从中选择。

![在 mux16 上保留结构选择，四输入 LUT 映射少一层](../figures/dch.svg)

## 何时用

准备运行 [`if`](if.md) 时，如果担心一轮重写过早舍弃了有利于映射的结构，可以先试一次 `dch`。输入必须是经 [`strash`](strash.md) 处理的与反相器图（AIG）。若正在使用 `&get` 导入的网络，请看 [`&dch`](gia-dch.md)。

## 快速上手

先生成备选结构，再映射到最多四输入的查找表（LUT）。

```abc
read examples/pilot.blif
strash
dch -v
print_stats
if -K 4
print_stats
```

在 `dch -v` 最后的 `STATS` 行看 `Choices`，前面的同名字段属于中间统计。本示例得到 6 个选择。映射后有 7 个逻辑节点（`nd`），深度为 2 层（`lev`）。

用相同输入直接映射，作为对照。

```abc
read examples/pilot.blif
strash
if -K 4
print_stats
```

直接映射得到 7 个节点、3 层。这次两种方案的节点数相同，有选择时少了一层。其他电路可能没有收益。

### 对照实验

两侧均为 **映射节点数 / LUT 层数**。中间的 `choice` 取自 `dch` 后、映射前的 `print_stats`。

| 电路 | `if -K 4` | `choice` | `dch` → `if -K 4` |
| --- | --- | --- | --- |
| `pilot` | 7 / 3 | 6 | 7 / 2 |
| `shared` | 3 / 1 | 1 | 3 / 1 |
| `adder8` | 18 / 6 | 16 | 18 / 6 |
| `mux16` | 13 / 4 | 15 | 13 / 3 |
| `i10` | 862 / 17 | 602 | 753 / 12 |

`mux16` 的中间图从 45 个与节点增至 90 个。映射后仍为 13 个节点，少了 1 层，代价是输入连接数 `edge` 从 45 增至 50。`adder8` 即使有 16 个选择，节点数与层数也没变。深度相同时可再查连接数，判断保留这一步是否值得。

从手册根目录启动已加载 `abc.rc` 的 ABC，运行 `read examples/lab/mux16.blif; strash; dch; print_stats; if -K 4; print_stats; cec examples/lab/mux16.blif`。每次对照另开会话。直接映射时删掉 `dch; print_stats;`，保留映射后的统计。末尾的 `cec` 对照原始输入检查等价性。

`pilot` 在 `examples/`，其余三个 BLIF 在 `examples/lab/`。`i10` 是外部对照，手册不附该文件。参见[输入与复现方法](../experiments.md)。

## 工作原理

例如 `a·(b+c)` 和 `a·b+a·c` 表示同一函数，却可能与电路中已有的节点共享不同部分。映射器也可以在不同位置划分 LUT 的输入边界。

默认路径把原始电路和两轮压缩得到的电路组合起来。首先用仿真找出可能等价的节点，再用布尔可满足性求解（SAT）检查它们能否在某组输入下产生不同结果。反例会拆分候选组，证明等价的结构才有资格成为备选。最后 `dch` 用带备选结构的 AIG 替换当前网络。

### 用四组输入找候选

取 `x = a·(b+c)`、`y = a·b+a·c`，再加入一个容易混淆的 `z = a·c`。按 `abc` 的顺序给出 `000、010、101、111`，三个节点的输出序列都是 `0011`。这个序列叫仿真签名。再试 `110`，x 和 y 都输出 1，z 却输出 0。一次反例就能把 z 从组中分出去。

默认 DCH 引擎先随机仿真分组，再用七轮随机仿真细分。对剩余的同极性非常量候选，SAT 求解器尝试让一个为 1、另一个为 0，再检查相反方向。找到反例后重新仿真并拆组。所有必要方向都证明不可满足时，才记录等价关系。用完 `-C` 的预算仍未判定时，跳过这次合并。

### 证明之后还有一道筛选

如果 y 的实现依赖 x，把 y 当成 x 的备选就可能产生组合环。重建时还要排除不合适的扇出、已经重合的结构等。因此最终 `Choices` 只反映可保留的备选。它们由映射器选择，无需给实际电路增加控制端口。对于前面的例子，若已有 `b+c`，使用 x 可省一次计算。若 `a·b` 与 `a·c` 都已存在，使用 y 可能更省。

### 怎样决定是否保留这一步

- 用同一份输入和相同的 `-K` 比较 [`if`](if.md) 映射后的节点数与层数。带备选的中间图通常更大。目标是标准单元时，用 [`map`](map.md) 比较面积和延迟。
- 综合耗时占主导时先试 `-f`。若未决较多，可增大 `-C`。若大量候选被反例否定，可试增大 `-W`，在 SAT 前做更多仿真。
- 普通工作区的 `dch` 会返回带备选的 AIG。若下一步是 [`&if`](gia-if.md)，用 [`&get -s`](gia-get.md) 显式传递这些选择。图已经在 GIA 中时，直接用 [`&dch`](gia-dch.md)。后者另提供 `-e` 直接规约当前图的路径。

## 参数

`dch [-W n] [-C n] [-S n] [-sptgcfrxvh]`。三个数值选项接受非负整数。开关每写一次就反转初始状态，`-h` 除外。

### 常用选项

| 选项 | 初始值 | 含义 |
| --- | --- | --- |
| `-C n` | 1000 | 每次节点等价检查的冲突预算。增大它允许 SAT 求解器搜索更久。 |
| `-f` | 关 | 使用较轻的综合流程，跳过部分变换。 |
| `-v` | 关 | 打印综合、仿真和证明等阶段的统计，具体字段取决于所选引擎。 |
| `-h` | — | 显示用法。 |

### 高级选项

| 选项 | 初始值 | 含义 |
| --- | --- | --- |
| `-s` | 开 | 控制三份快照的合成。此版本建议保持开启，原因见下。 |
| `-W n` | 8 | 初始仿真使用的机器字数。建议取正整数。 |
| `-S n` | 5000 | SAT 变量数超过该阈值且自上次重建已调用超过 100 次时，回收求解器。0 关闭阈值检查。 |
| `-p` | 关 | 在生成快照时启用考虑功耗的逻辑重写。 |
| `-t` | 开 | 出现反例后，在传递扇出范围内重仿真相关等价类。 |
| `-r` | 关 | 跳过结构上依赖多余输入的备选实现。 |
| `-g` | 关 | 用基于 GIA 的 CEC 引擎构造选择。 |
| `-c` | 关 | 在 `-g` 路径中启用电路级 SAT，此时 `-C` 上限为 100。 |
| `-x` | 关 | 选择 `Cec_ComputeChoicesNew` 路径，优先于 `-g`。 |

## 易错点

- 不要用 `dch -s` 作为快速模式。它关闭快照生成，但默认转换仍按三份输出取样，可能触发断言或丢失输出。需要轻量综合时用 `-f`。
- `-W`、`-S`、`-t`、`-r` 针对默认 DCH 引擎。`-g` 和 `-x` 走其他证明路径，不能假定所有参数仍生效。
- 本命令搜索同一电路内的等价节点。要核对两个完整组合电路，请用 [`cec`](cec.md)。

## 源码与延伸阅读

- [注册](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L101) · `abcSweep.c`
- [入口、选项与输入要求](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L372-L489) · `abcSweep.c`
- [快照开关与引擎选择](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcDar.c#L1880-L1919) · `abcDar.c`
- [按输出间隔转换](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/aig/gia/giaAig.c#L365-L395) · `giaAig.c`
- [三份快照及其组合](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/dar/darScript.c#L632-L680) · `darScript.c`
- [DCH 参数初值](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/dch/dchCore.c#L45-L60) · `dchCore.c`
- [生成选择与仅证明等价的区别](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/dch/dchCore.c#L89-L155) · `dchCore.c`
- [SAT 超时、证明与反例](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/dch/dchSweep.c#L73-L92) · `dchSweep.c`
- [SAT 求解器重建条件](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/dch/dchSat.c#L57-L67) · `dchSat.c`
- [其他证明路径及冲突预算](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/cec/cecChoice.c#L385-L433) · `cecChoice.c`
- [`Dch_CreateCandEquivClasses`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/dch/dchSim.c#L264-L289) 建立并细分仿真候选组。
- [`Dch_NodesAreEquiv`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/dch/dchSat.c#L45-L158) 根据极性检查不一致的两个方向。
- [`Dch_DeriveChoiceAigNode`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/dch/dchChoice.c#L443-L500) 检查依赖关系并排除组合环。
- [`Abc_NtkFromDarChoices`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcDar.c#L1395-L1450) 把选择写回普通网络。

[FRAIGs: A Unifying Representation for Logic Synthesis and Verification](https://people.eecs.berkeley.edu/~alanmi/publications/2005/tech05_fraigs.pdf#page=4) 的第 5 节讨论了怎样在综合中保留结构选择。
