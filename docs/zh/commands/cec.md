# `cec`

[English](../../en/commands/cec.md)

检查两个电路在相同的组合输入下是否总能产生相同的输出。若发现差异，ABC 通常会给出一个能复现差异的输入，即反例。

![输入为 1 和 0 时与门和或门输出不等](../figures/cec.svg)

## 何时用

运行 [`resyn2`](resyn2.md) 等优化流程后，将当前网络与原文件比较。也可以直接比较两份网表。对有寄存器的设计，`cec` 把状态边界当作组合端口，检查单步逻辑。跨周期行为需要时序等价检查。

## 快速上手

**验证一次优化。**

```abc
read examples/pilot.blif
strash
balance
cec examples/pilot.blif
```

预期看到 `Networks are equivalent`。文件提供原始参考，当前网络包含 [`balance`](balance.md) 的结果。

**故意构造一个反例。**

```abc
read examples/pilot.blif
strash -i
cec examples/pilot.blif
```

[`strash -i`](strash.md) 反转了所有主输出。这次 `Networks are NOT EQUIVALENT` 正是预期结果。例如，10 个输入全为 0 时，当前网络的 `match` 为 1，原文件的 `match` 为 0。如果看到 `undecided`，说明资源限制内没有得到结论。

### 对照实验

每次在新会话中直接比较两个 BLIF 文件。前三组只变动逻辑或证明方式，后两组只变动端口对应规则。

| 命令 | 实测 | 核对要点 |
| --- | --- | --- |
| `cec and2.blif and2.blif` | 等价 | 相同文件 |
| `cec and2.blif or2.blif` | 不等价 | a = 1, b = 0 |
| `cec -s and2.blif or2.blif` | 不等价 | a = 1, b = 0 |
| `cec left.blif swapped.blif` | 等价 | 按信号名对齐 |
| `cec -n left.blif swapped.blif` | 不等价 | 第一位 1，第二位 0 |

`left` 与 `swapped` 都计算 `y = a ∧ ¬b`，后者把输入声明从 `a b` 换成 `b a`。按位置喂入 `1 0`，左边读成 `a=1, b=0`，右边却读成 `b=1, a=0`。在调试内部逻辑前，先检查两侧的输入和输出分别如何配对。

[术语速查](../glossary.md) · [实验方法与输入](../experiments.md)

## 工作原理

### 一个反例就足以推翻等价性

设两个电路共享两个单比特输入 `a` 和 `b`，都只有一个输出 `y`。左侧算 `L = a ∧ b`，右侧算 `R = a ∨ b`。把两个输出送入异或门，得到差异检测电路（miter）的输出 `M = L ⊕ R`。`M` 只在两侧给出不同答案时为 1。

| a | b | 左侧 L | 右侧 R | 差异 M |
| --- | --- | --- | --- | --- |
| 0 | 0 | 0 | 0 | 0 |
| 0 | 1 | 0 | 1 | 1 |
| **1** | **0** | **0** | **1** | **1** |
| 1 | 1 | 1 | 1 | 0 |

如果只测 `00` 和 `11`，两边的输出完全一致。加入 `a = 1, b = 0` 就能定位差异。多输出时，把各对输出的异或结果再相或，得到 `M = (L₁ ⊕ R₁) ∨ … ∨ (Lₙ ⊕ Rₙ)`。只要一个输出不一致，`M` 就为 1。

ABC 向布尔可满足性（SAT）求解器提出的问题是，**有没有一组允许的输入能使 `M = 1`？**

| 求解结果 | 能得出的结论 | 下一步 |
| --- | --- | --- |
| SAT，可满足 | 找到了使两边不同的输入。 | 把反例代入两边，检查第一个不同的输出。 |
| UNSAT，不可满足 | 在本次端口对应关系和输入约束下，两边等价。 | 确认约束符合设计意图。 |
| `undecided`，未决 | 预算用完，尚无结论。 | 试试按输出分区，或调整实际所用求解路径的预算。 |

### 先看结构，再证明功能

**结构哈希**能直接解决一部分问题。ABC 将两边放入同一个与反相器图（AIG）。`a ∧ b` 与 `b ∧ a` 在输入排序后共享同一节点 `u`，于是 `u ⊕ u` 化为 0。若对应输出正好互为反相，`u ⊕ ¬u` 化为 1。快速上手中的 `strash -i` 就能触发这种判定。

**功能归约**能发现结构不同的相同函数。例如 `(a ∧ b) ∨ (a ∧ c)` 与 `a ∧ (b ∨ c)` 的顶层门不同，单靠输入排序无法证明分配律。在结构检查无法判定时，默认流程先试全零输入，再尝试有预算的 SAT 求解。若仍未决，才可能进入 FRAIG（功能归约的 AIG）流程。

1. 用多组输入模拟内部节点，按输出序列筛出可能等价的节点对。上表的 `00`、`11` 说明仅靠采样会遗漏差异。
2. 对候选对单独询问 SAT 求解器，能否让两者输出不同。证明不可能时，就能用一个代表节点替代另一个。
3. 找到反例时，用它重新模拟，可能同时排除多组错误配对。局部检查超出预算时，保留尚未证明的节点。最后仍要判定整个 miter。

### 手算一次 SAT 编码

合取范式（CNF）把条件写成一组必须同时成立的子句。每个子句内部是“或”。给左右输出各设一个变量，可用下面八个子句描述表里的不等价问题。这是一种便于手算的编码，ABC 实际可能合并逻辑再生成子句。

| 条件 | 必须同时成立的子句 |
| --- | --- |
| `L = a ∧ b` | `(¬L ∨ a) ∧ (¬L ∨ b) ∧ (L ∨ ¬a ∨ ¬b)` |
| `R = a ∨ b` | `(¬a ∨ R) ∧ (¬b ∨ R) ∧ (¬R ∨ a ∨ b)` |
| `M = 1` | `(L ∨ R) ∧ (¬L ∨ ¬R)` |

第一行前两项要求 `L = 1` 时两个输入都为 1，第三项约束反方向。最后一行要求两个输出至少一个为 1，且不能同时为 1。代入 `a = 1, b = 0`，第一行强制 `L = 0`，第二行强制 `R = 1`，第三行成立。若删掉第三行，就只验证了两电路可以同时计算，丢掉了寻找差异的目标。

### 哪些输入和端口参与证明

**端口配对决定了被比较的函数。** 默认按名称对应。假设两边都实现 `y = a ∧ ¬b`，但输入声明分别为 `a, b` 和 `b, a`。若使用 `-n` 按位置配对，第一组的 `a` 会接到第二组的 `b`。输入向量 `10` 就会产生 1 和 0。出现这种反例时应先核对接线。

**外部无关条件（EXDC）限定了输入范围。** 默认的非分区流程把单输出掩码 `D` 加到差异电路上，实际检查 `M ∧ ¬D`。若上例中 `D = a ⊕ b`，两处差异都被屏蔽，只剩 `00` 和 `11` 需要一致。此时等价结论只对限定范围成立。

只有一边带 EXDC 时用该掩码。两边都带时，ABC 先比较两份 EXDC，再用第一份掩码比较主电路，应分别阅读两次结论。`-s`、`-P` 正值和 `-p` 分支不会加上这层掩码，切换求解路径时可能改变问题本身。

### 何时改用其他检查器

| 设计情况 | 选择理由 |
| --- | --- |
| 逻辑优化前后，端口名保留 | 用 `cec`，让 ABC 按名称匹配。 |
| 设计在 ABC9 的 GIA 工作区，且端口顺序已经核实 | 可用 `&cec`。此版本按位置配对，`&cec -n` 切换朴素 SAT 检查，`&cec -s` 切换静默输出。 |
| 寄存器已重定时、状态编码变化，或要从初始状态比较多周期行为 | 先明确初始状态和时序对应关系，再考虑 `dsec` 等时序等价工具。 |

`cec` 把寄存器输出当作自由输入，把下一状态当作需要比较的输出。若反例要求进入复位后根本到不了的状态，它仍能说明组合逻辑不同，能否在运行中发生还需时序分析。

## 参数

用法为 `cec [-T num] [-C num] [-I num] [-P num] [-psnvh] [file1 [file2]]`。

| 文件数 | 比较对象 |
| --- | --- |
| 0 | 当前网络与其记录的外部规格文件。该路径必须仍可读取。 |
| 1 | 当前网络与指定文件。 |
| 2 | 两个指定文件。无需先读入当前网络。 |

数值参数使用非负整数。布尔开关每出现一次就反转一次。

| 参数 | 默认值 | 作用 |
| --- | --- | --- |
| `-s` | 关 | 选择直接 SAT 求解，默认使用 FRAIG + SAT 流程。 |
| `-n` | 关 | 从按名称匹配改成按顺序匹配组合输入、输出。 |
| `-p` | 关 | 自动划分多输出问题。 |
| `-P num` | 0 | 每个分区的输出数量，0 表示不指定固定大小。 |
| `-C num` | 10000 | 直接 SAT 路径的冲突数上限。 |
| `-I num` | 0 | 直接 SAT 路径的子句检查次数上限。 |
| `-T num` | 20 | 帮助中标作近似秒数限制。本版本的默认证明路径未应用该数值。 |
| `-v` | 关 | 请求详细输出。本版本的默认路径未将此开关传给 Ivy 的参数结构。 |
| `-h` | — | 打印用法。 |

若混用求解选项，优先顺序是 `-p`、正值 `-P`、`-s`、默认流程。只有走到直接 SAT 路径才会使用 `-C` 和 `-I`。

## 易错点

- **先确认端口对应关系。** `write_aiger` 默认省去端口名。若出现 `Primary input ... is different` 和 `Miter computation has failed`，比较还没开始。可以用 `write_aiger -s` 保留名称，或在确认端口顺序一致后改用 `cec -n`。
- **自动化测试要检查结论文本。** 入口函数在完成求解调用后统一返回 0。匹配完整的 `Networks are equivalent`，并单独处理不等价、未决和执行错误。
- 默认路径会处理外部无关条件（EXDC）。`-s` 走不同的 miter 构造流程，含 EXDC 的设计需先确认希望比较的输入范围。

## 源码与延伸阅读

### 沿着快速上手追踪一次调用

以 `cec examples/pilot.blif` 为例。看第二段反例时，在第 4 步就能确定结果。只有尚未判定的例子才继续进入证明器。

1. **选择网络。** [命令注册](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L107) 指向 [Abc_CommandCec](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L906-L1043)。它解析选项，调用 [Abc_NtkPrepareTwoNtks](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abc/abcUtil.c#L1532-L1622) 复制当前网络、从文件读入参考网络，按需将两者转成 AIG。
2. **选择检查器。** 未指定分区或 `-s` 时，入口进入 [Abc_NtkCecFraig](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcVerify.c#L123-L189)。这个函数负责处理 EXDC，调用 [Abc_NtkMiter](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcMiter.c#L59-L116) 构造差异电路。
3. **连接信号。** [Abc_NtkCompareSignals](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abc/abcCheck.c#L749-L762) 检查接口。`Abc_NtkMiterInt` 在同一张图上构造两边的逻辑，[Abc_NtkMiterFinalize](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcMiter.c#L281-L337) 将输出对交给 [Abc_AigMiter](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abc/abcAig.c#L768-L807) 做异或及归并。EXDC 分支第二次调用时改用 `M ∧ ¬D`。
4. **检查常量。** [Abc_NtkMiterIsConstant](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcMiter.c#L682-L713) 对单输出 miter 返回 1 表示常量 0，返回 0 表示常量 1。这里返回 −1 只表示结构检查无法判定，还要继续求解。
5. **搜索差异。** [默认调用点](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcVerify.c#L219-L224) 进入 [Abc_NtkIvyProve](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcIvy.c#L503-L594)。先试全零输入，再调用 [Fra_FraigSat](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/fra/fraCec.c#L164-L275)，其中 `Cnf_Derive` 生成子句，`sat_solver_solve` 求解。若仍未决，可进入 [Ivy_FraigProve](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/aig/ivy/ivyFraig.c#L308-L361) 的迭代流程，之后还有一次 SAT 回退机会。
6. **解释结果。** [判定结果](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcVerify.c#L219-L241) 将最终的 1、0、−1 分别解释为等价、不等价和未决。有模型时，[Abc_NtkVerifyReportError](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcVerify.c#L906-L976) 把同一输入代回两边。报告末尾的 `Input pattern` 只列出第一份电路中影响首个错误输出的输入。

### 两条值得展开的分支

- **进入 FRAIG 时。** [Ivy_FraigPerform_int](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/aig/ivy/ivyFraig.c#L414-L433) 先调用 [Ivy_FraigSimulate](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/aig/ivy/ivyFraig.c#L1615-L1649) 对候选节点分组，再调用 [Ivy_FraigSweep](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/aig/ivy/ivyFraig.c#L1968-L1995) 遍历节点。[Ivy_FraigAnd](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/aig/ivy/ivyFraig.c#L2027-L2067) 根据局部 SAT 结果决定合并、保留还是用反例重新模拟。
- **选择 `-s` 时。** [Abc_NtkCecSat](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcVerify.c#L56-L108) 仍先检查常量，必要时重组 miter，再交给 [Abc_NtkMiterSat](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcSat.c#L57-L116)。在未启用 CUDD 的构建中，[Abc_NtkMulti](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcMulti.c#L648-L652) 的备用实现返回空指针。若看到 `Renoding for CNF has failed`，请检查构建配置。

其他入口与端口处理可查阅 [`&cec`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L3024-L3049)、[`dsec`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L498-L516)、[名称重写](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abc/abcNames.c#L620-L627) 和 [AIGER 端口名称选项](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L2299-L2379)。

### 论文导读

- Mishchenko、Chatterjee、Jiang、Brayton（2005），[FRAIGs: A Unifying Representation for Logic Synthesis and Verification](https://people.eecs.berkeley.edu/~alanmi/publications/2005/tech05_fraigs.pdf)。重点看仿真如何提出候选，以及 SAT 反例如何帮助细分候选集合。
- Mishchenko、Chatterjee、Brayton（2006），[Improvements to Combinational Equivalence Checking](https://people.eecs.berkeley.edu/~alanmi/publications/2006/iccad06_cec.pdf)。第 2 节介绍 miter 和 CNF 编码，第 3.2 节解释了为什么要交替求解内部节点和输出端的 SAT 问题。
