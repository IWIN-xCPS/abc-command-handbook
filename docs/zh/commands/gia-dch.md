# `&dch`

[English](../../en/commands/gia-dch.md)

在 ABC9 的 GIA 图中寻找等价结构。默认保留备选实现供映射器选择，`-e` 则直接合并等价节点。

![两个等价实现供映射器选择](../figures/gia-dch.svg)

## 何时用

在 [`&if`](gia-if.md) 映射前运行，可以让映射器考察更多查找表（LUT）边界。如果已有传统 AIG 而且后续只用 [`if`](if.md)，请改用 [`dch`](dch.md)。

## 快速上手

将当前电路导入 GIA，保留选择，再做四输入 LUT 映射。

```abc
read examples/pilot.blif
strash
&get
&dch -v
&ps
&if -K 4
&ps
```

本示例可在 `&dch -v` 最后的 `STATS` 行看到 `Choices = 6`，也能在第一次 `&ps` 看到 `ch = 6`。第二次 `&ps` 的 `Mapping` 行显示 7 个 LUT、2 层。

换一个目标，只合并可以证明等价的节点。

```abc
read examples/pilot.blif
strash
&get
&ps
&dch -e
&ps
```

本示例的两次统计均为 `and = 20`、`lev = 7`。直接合并没有改变规模或深度。上一个例子中的选择来自额外合成的等价结构。

### 对照实验

固定 `&if -K 4`，只改变映射前的一步。`ch` 取自默认 `&dch` 后的 `&ps`。其余数对读作 **LUT 数 / LUT 层数**。

| 电路 | 直接映射 | `ch` | `&dch` | `&dch -e` |
| --- | --- | --- | --- | --- |
| `pilot` | 7 / 3 | 6 | 7 / 2 | 7 / 3 |
| `shared` | 3 / 1 | 1 | 3 / 1 | 3 / 1 |
| `adder8` | 18 / 6 | 16 | 18 / 6 | 18 / 6 |
| `mux16` | 13 / 4 | 15 | 13 / 3 | 13 / 4 |
| `i10` | 851 / 17 | 754 | 742 / 12 | 794 / 17 |

`i10` 保留备选时有 4251 个与节点，直接合并后只有 2249 个。映射后前者反而少 52 个 LUT、少 5 层。再看 `adder8`，有 16 个选择也没改变最终指标。如果器件只支持三输入 LUT，`pilot` 上保留选择会把 8 / 4 变为 9 / 3，需要权衡面积与深度。

[术语速查](../glossary.md) · [实验方法与输入](../experiments.md)

## 工作原理

### 同一个函数，为什么要留两种写法

设 `x = (a·b)·c`、`y = a·(b·c)`。两式对所有输入都给出相同的值。若电路中已经算过 `a·b`，选 x 可以复用它。若 a 到达较晚，先算出 `b·c` 可能更快。

手算一次。假设每个二输入 LUT 延迟为 1，a、b、c 的到达时间分别为 2、0、0。

| 写法 | 第一个 LUT 的输出到达时间 | 最终到达时间 |
| --- | --- | --- |
| `(a·b)·c` | `max(2, 0) + 1 = 3` | `max(3, 0) + 1 = 4` |
| `a·(b·c)` | `max(0, 0) + 1 = 1` | `max(2, 1) + 1 = 3` |

若可用三输入 LUT，且只考虑这个输出，两式都能装进一张表，最早都在时刻 3 输出。这解释了为什么有些选择可以减少映射深度，有些即使保留下来也无收益。图里的选择关系只供综合工具使用，不会给电路添加选择信号或多路器。

### 从仿真签名到等价证明

默认流程保留原图、第一轮压缩后的图和第二轮压缩后的图，按输入位置对齐并共享相同子图。这样就能在一次扫描内比较不同快照的内部节点。

**候选分组。** 将同一批输入向量施加到所有节点。某个节点依次产生的输出比特串就是它的仿真签名。DCH 根据全零输入时的相位对齐正反极性，再按签名分组。本版本先仿真一批，再用七批随机仿真细分候选组。`-W` 控制每批的字数。

只取 `000、001、101、111` 四组输入作示意。上面的 x 和 y 都得到 `0001`，但 `h = a·b` 也得到 `0001`。增加 `110` 后，h 输出 1，x 和 y 输出 0。一个反例就能把 h 分出去。

**SAT 检查。** 对仍在同一组、且经过结构化简仍是不同节点的候选，求解器尝试构造能让两个信号不同的输入。对同极性的非常量节点，这相当于分别检查 `x=1, y=0` 和 `x=0, y=1`。

| 结果 | 对选择的影响 |
| --- | --- |
| 找到反例（SAT） | 重新仿真相关节点，拆分候选组。一次反例也可能排除其他错误配对。 |
| 所有必要方向都不可满足（UNSAT） | 记录已经证明的等价关系。 |
| 预算耗尽，结论未决 | 跳过这次合并。依赖该结果的后续证明也可能被跳过。 |

### 保留选择还是直接规约

默认路径把可用的等价实现挂到代表节点上。已经有普通扇出、可能形成组合环或在重建后与代表重合的备选会被过滤。因此证明数、`Choices` 数和最终节省的 LUT 数分别衡量三件事。[`&if`](gia-if.md) 会合并这些等价实现的候选割，再决定在哪里划分 LUT。

- **准备映射**时先跑默认 `&dch`。让映射器考虑所有保留下来的边界。`-m` 或 `-n` 会提前选定单一实现，分别按逻辑层级或随机挑选。
- **只想消除现有冗余**时用 `-e`。它跳过快照综合，在当前图上证明并合并等价节点。要比较两张完整组合电路，请用 [`cec`](cec.md)。
- **运行太慢**时先读 `-v` 统计。综合耗时多可试 `-f`。若很多 SAT 查询未决，可对照提高 `-C`。若反例很多，可试增大 `-W` 提前分组，代价是更多仿真工作。请固定 K 对比映射后的 `lut` 和 `lev`，同时记录耗时。

## 参数

`&dch [-W n] [-C n] [-S n] [-sptfremngcxyvh]`。数值选项接受非负整数。除 `-h` 外，每个开关都反转当前设置。

### 常用选项

| 选项 | 初始值 | 含义 |
| --- | --- | --- |
| `-e` | 关 | 直接合并当前图上的等价节点。 |
| `-m` | 关 | 生成选择后优先保留逻辑层级低的实现。 |
| `-n` | 关 | 生成选择后随机挑选实现，结果可能随运行变化。 |
| `-C n` | 1000 | 每次节点等价检查的冲突预算。增大它允许 SAT 求解器搜索更久。 |
| `-f` | 关 | 使用较轻的综合流程，跳过部分变换。 |
| `-v` | 关 | 打印综合、仿真和证明等阶段的统计，具体字段取决于所选引擎。 |
| `-h` | — | 显示用法。 |

### 高级选项

| 选项 | 初始值 | 含义 |
| --- | --- | --- |
| `-s` | 开 | 切换 `fSynthesis` 标志。本版本默认路径始终合成快照，见下。 |
| `-W n` | 8 | 初始仿真使用的机器字数。建议取正整数。 |
| `-S n` | 5000 | SAT 变量数超过该阈值且自上次重建已调用超过 100 次时，回收求解器。0 关闭阈值检查。 |
| `-p` | 关 | 在生成快照时启用考虑功耗的逻辑重写。 |
| `-t` | 开 | 出现反例后，在传递扇出范围内重仿真相关等价类。 |
| `-r` | 关 | 跳过结构上依赖多余输入的备选实现。 |
| `-g` | 关 | 用基于 GIA 的 CEC 引擎构造选择。 |
| `-c` | 关 | 在 `-g` 路径中启用电路级 SAT，此时 `-C` 上限为 100。 |
| `-x` | 关 | 选择 `Cec_ComputeChoicesNew` 路径，优先于 `-g`。 |
| `-y` | 关 | 选择 `Cec_ComputeChoicesNew2`。证明路径优先级为 `-x`、`-y`、`-g`、默认 DCH。 |

## 易错点

- `&dch` 只更新 GIA。用 `&ps` 看结果。若显示 `There is no AIG`，先运行 `&get`。含 barrier buffer 的设计不能直接运行该命令。
- `-e` 使 `-m`、`-n` 和 `-g/-x/-y` 所在分支都不执行。若同时使用 `-m` 和 `-n`，随机选择优先。
- 虽然帮助列出 `-s`，但 `Dar_ManChoiceNew` 直接调用综合函数，忽略该标志。若只想减少综合工作量，可尝试 `-f`。

## 源码与延伸阅读

### 默认路径的调用顺序

1. **命令入口。** [`&dch`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L140) 注册到 [`Abc_CommandAbc9Dch`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L3996-L4136)。它调用 [`Dch_ManSetDefaultParams`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/dch/dchCore.c#L45-L60) 设置参数，再检查 GIA 和 barrier buffer。
2. **构造快照。** [`Gia_ManPerformDch`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/aig/gia/giaAig.c#L639-L663) 把图转为 AIG，交给 [`Dar_ManChoiceNew`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/dar/darScript.c#L849-L907)。[`Dar_NewChoiceSynthesis`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/dar/darScript.c#L632-L680) 依次调用 `Dar_NewCompress` 和 `Dar_NewCompress2`，由 [`Gia_ManChoiceMiter`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/aig/gia/giaDup.c#L3936-L3969) 对齐三份图的输入。[`Gia_ManToAigSkip`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/aig/gia/giaAig.c#L365-L395) 遍历各版本逻辑，每组三个对应输出保留一个。
3. **生成候选。** [`Dch_ComputeChoices`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/dch/dchCore.c#L89-L123) 调用 [`Dch_CreateCandEquivClasses`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/dch/dchSim.c#L264-L289)。[`Dch_PerformRandomSimulation`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/dch/dchSim.c#L167-L251) 按拓扑顺序计算签名，[`Dch_ClassesPrepare`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/dch/dchClass.c#L336-L429) 建立候选类。后续仿真通过 `Dch_ClassesRefine` 拆分类。
4. **逐节点证明。** [`Dch_ManSweep`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/dch/dchSweep.c#L106-L140) 调用 [`Dch_ManSweepNode`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/dch/dchSweep.c#L49-L93) 比较节点与其代表。[`Dch_NodesAreEquiv`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/dch/dchSat.c#L45-L158) 用 [`Dch_CnfNodeAddToSolver`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/dch/dchCnf.c#L287-L322) 按需加入逻辑约束，再调用 `sat_solver_solve` 检查相反赋值。发现反例时，默认调用 [`Dch_ManResimulateCex`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/dch/dchSimSat.c#L177-L212) 细分相关组。
5. **写回选择。** [`Dch_DeriveChoiceAig`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/dch/dchChoice.c#L501-L544) 通过 `Dch_DeriveChoiceAigInt` 逐个调用 [`Dch_DeriveChoiceAigNode`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/dch/dchChoice.c#L443-L500) 检查合法性。[`Gia_ManFromAigChoices`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/aig/gia/giaAig.c#L151-L199) 把选择链写入 `pSibls`。随后 `&if` 的 [`Gia_ManToIf`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/aig/gia/giaIf.c#L895-L951) 读取这条链。

### 其他分支

- `-e` 由入口直接调用 [`Dch_ComputeEquivalences`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/dch/dchCore.c#L136-L155)，通过 `Gia_ManReprFromAigRepr` 回填代表节点，再调用 [`Gia_ManEquivReduce`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/aig/gia/giaEquiv.c#L689-L761) 规约。
- `-m` 和 `-n` 在快照路径之后调用 {reduce2}。`-g`、`-x`、`-y` 分别走 [`Cec_ComputeChoices`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/cec/cecChoice.c#L385-L433)、`Cec_ComputeChoicesNew`、`Cec_ComputeChoicesNew2`。这些引擎使用的仿真和证明参数有所不同。

### 论文和实现的对应关系

- Mishchenko 等，[FRAIGs: A Unifying Representation for Logic Synthesis and Verification](https://people.eecs.berkeley.edu/~alanmi/publications/2005/tech05_fraigs.pdf#page=4)，2005。第 5 节说明如何用仿真缩小搜索范围，再用 SAT 反例细分候选。具体批次与预算见上面的固定版本源码。
- Mishchenko、Chatterjee 与 Brayton，[Improvements to Technology Mapping for LUT-Based FPGAs](https://people.eecs.berkeley.edu/~alanmi/publications/2006/tcad06_map.pdf#page=8)，IEEE TCAD，2007。图 4、5 展示怎样把结构不同的网络合成带选择的图，解释了保留等价节点对映射的价值。
