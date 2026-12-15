# `sat`

[English](../../en/commands/sat.md)

求解当前组合网络，判断是否存在让目标输出为 1 的输入。

![与门和或门的两个差异输入都不违反单向蕴含](../figures/sat.svg)

## 何时用

先把问题写成一个信号。想知道什么输入能开启电路，就把使能信号接到输出。想证明两个实现等价，就用 [`miter`](miter.md) 生成差异输出。若必须从初态沿多个时钟周期寻找输入序列，改用 [`bmc`](bmc.md) 或 [`pdr`](pdr.md)。

## 快速上手

```abc
read examples/flows/and.blif
strash
sat
write_cex sat.txt
print_status
```

与门返回 `SATISFIABLE`，`Status = 0`。打开 `sat.txt` 可见 `11`，按输入顺序是 `a=1,b=1`。即使 `print_status` 同时显示 `Cex is not defined.`，这个组合解仍然有效。

```abc
miter -i examples/flows/and.blif examples/flows/or.blif
sat -C 1000
print_status
```

第二个问题是“与门为真而或门为假是否可能”。结果为 `UNSATISFIABLE`，`Status = 1`。因此 `a ∧ b` 蕴含 `a ∨ b`。`-C 1000` 给本次搜索设置冲突预算。

### 对照实验

令 A 为与门，B 为或门。每行从已加载 `abc.rc` 的新会话开始，先执行“建立电路”一列，再执行 `sat; print_status`。这里使用 `sat` 的默认预算。

| 目标 | 建立电路 | 结果 | `Status` |
| --- | --- | --- | --- |
| a ∧ b | `read_truth 8; strash` | SATISFIABLE | 0 |
| a ⊕ b | `read_truth 6; strash` | SATISFIABLE | 0 |
| 0 | `read_truth 0; strash` | UNSATISFIABLE | 1 |
| A ⊕ B | `miter examples/flows/and.blif examples/flows/or.blif` | SATISFIABLE | 0 |
| A ∧ ¬B | `miter -i examples/flows/and.blif examples/flows/or.blif` | UNSATISFIABLE | 1 |

试输入 `01`。A 输出 0，B 输出 1，足以证明两者不等价。要推翻 A 蕴含 B，则必须让 A 输出 1、B 输出 0。四种输入都做不到，最后一行因此无解。只有倒数第二行的目标能检查两个方向上的差异。

`Status = 0` 表示找到了让目标为 1 的输入。若你想证明某种行为不可能，应把违例接到目标输出，再寻找 `UNSATISFIABLE`。

## 工作原理

### 手算一个与门的 CNF

合取范式（CNF）要求一组子句同时成立。每条子句是若干变量或其取反的“或”。给内部线命名 `y`，把 `y = a ∧ b` 拆成两个方向的约束。

1. `¬y ∨ a` 和 `¬y ∨ b` 保证 `y` 为真时两个输入都为真。

2. `y ∨ ¬a ∨ ¬b` 保证两个输入都为真时，`y` 也为真。

3. 再加一个单文字子句 `y`，明确要求输出为 1。否则 `a=b=y=0` 也符合与门的定义。

代入 `y=1`，前两条只剩 `a` 和 `b`，无需猜测就得到 `11`。这叫单元传播。第二例还要求 `¬(a ∨ b)`，即 `¬a` 和 `¬b`，传播时立即产生矛盾。

### 从电路到搜索

在 [`strash`](strash.md) 生成的 AIG 上，`Abc_NtkMiterSat` 先建子句再化简。编码器从输出往输入走，可以把一串与门合成一个多输入门，也能专门处理多路选择器。因此实际子句数未必等于“每个与门三条”。要查看一种明确的文件编码，参见 [`write_cnf`](write_cnf.md)。

化简未决时，`sat_solver_solve` 进入搜索。求解器选择一个尚未确定的变量赋值并继续传播。若某条子句的每个文字都变假，就出现冲突。求解器追溯导致冲突的赋值，学习排除这类组合的新子句，再回退到能继续搜索的层次。这就是冲突驱动的子句学习（CDCL）。

### 把返回值翻译回电路问题

`SATISFIABLE`（0）给出一个输入。单输出时，命令会重新仿真验证这个解。若输出代表错误，解就是反例。`UNSATISFIABLE`（1）证明没有输入能触发目标。`UNDECIDED`（−1）表示求解尚无结论，可增加预算，或让 [`prove`](prove.md) 先后尝试求解与逻辑化简。

## 参数

`sat [-C num] [-I num] [-vh]`。布尔开关每出现一次就翻转一次。

| 参数 | 默认值 | 作用 |
| --- | --- | --- |
| `-C` | 0 | 冲突次数预算。0 表示不限制。 |
| `-I` | 0 | 子句检查次数预算。0 表示不限制。 |
| `-v` | 关 | 显示求解器搜索细节。若建模或化简已得出结论，可能没有搜索日志。 |
| `-h` | — | 打印用法。 |

## 易错点

- 多输出时先确定目标。AIG 路径将所有输出合成一个“或”子句，另一条基于 BDD 的逻辑网络路径逐个要求输出为真。若两个输出是 `x` 和 `¬x`，前者恒可满足，后者无解。显式构造单输出目标最清楚。
- 组合模型存在网络的 `pModel` 中。需要它时，在替换网络前执行 `write_cex`。时序反例有独立的存储位置。
- `-C` 和 `-I` 使用搜索计数，无法保证固定的运行秒数。含寄存器的网络会被拒绝。

## 源码与延伸阅读

- [注册](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L79) · `abcSat.c`
- [网络检查、解的仿真与状态](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L465-L577) · `abcSat.c`
- [Abc_NtkMiterSat 的建模、化简与求解](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcSat.c#L57-L130) · `abcSat.c`
- [AIG 编码和多路选择器识别](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcSat.c#L497-L606) · `abcSat.c`
- [AIG 顶层的单个子句](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcSat.c#L229-L239) · `abcSat.c`
- [逻辑网络逐个约束输出](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcSat.c#L792-L918) · `abcSat.c`
- [传播、冲突分析和回退](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/sat/bsat/satSolver.c#L1847-L1939) · `satSolver.c`
- [写出组合模型](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L3428-L3447) · `io.c`

- [An Extensible SAT-solver](https://link.springer.com/chapter/10.1007/978-3-540-24605-3_37) 介绍 MiniSat 的传播、决策和冲突学习，适合对照求解循环阅读。
