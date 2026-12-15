# `scorr`

[English](../../en/commands/scorr.md)

用多步归纳验证时序等价候选，合并在可达状态下行为相同的内部信号。

![两个次态函数 → 两者乘积恒为零 → 删除不再需要的逻辑锥 · 在 safe.blif 中，bad 初值为 0。两个次态对 en 的要求相反，bad 始终为 0，唯一的输出可以替换成常量。](../figures/scorr.svg)

## 何时用

本例在普通工作区的与反相图（AIG）上操作。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md)

## 快速上手

```abc
read examples/flows/safe.blif
strash
scorr -F 2
print_stats
```

输出示例

```text
interlock                     : i/o =    1/    1  lat =    0  and =      0  lev =  0
```

## 工作原理

互锁输出在可达状态下总为 0。示例把整个输出锥化为常量，`lat = 0`、`and = 0`，同时保留一个输出端口。

时序验证从初始寄存器状态出发，沿转移关系检查坏输出。有限帧展开寻找短反例，归纳证明则需要覆盖后续所有步。

## 参数

```text
scorr [-PQFCLSIVMNXRB <num>] [-cmplkodsefqvwh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-P num` | 分区大小上限，0 表示不分区 | 0 |
| `-Q num` | 分区重叠量，0 表示不重叠 | 0 |
| `-F num` | 归纳帧数，1 表示简单归纳 | 1 |
| `-C num` | 每个节点的冲突次数上限，0 表示不限 | 1000 |
| `-L num` | 考虑的逻辑层数上限，0 表示全部层 | 0 |
| `-S num` | 为反例增加的仿真帧数，0 表示不增加 | 2 |
| `-I num` | 停止并输出 SR 模型的迭代轮次，-1 表示不启用 | -1 |
| `-V num` | 重建 SAT 求解器所需的最少变量数 | 5000 |
| `-M num` | 重建 SAT 求解器所需的最少调用次数 | 250 |
| `-N num` | 将末尾指定数量的主输出视为约束，0 表示无约束 | 0 |
| `-X num` | 改善很小或没有改善的迭代次数 | 0 |
| `-R num` | 控制跳过部分约束的数值 | 0 |
| `-B num` | 可跳过的约束规模上限 | 0 |
| `-c` | 切换是否使用显式约束 | 否 |
| `-m` | 切换是否在存在约束时执行完全合并 | 否 |
| `-p` | 切换是否对齐 SAT 变量极性 | 否 |
| `-l` | 切换是否计算锁存器对应关系 | 否 |
| `-k` | 切换是否计算常量对应关系 | 否 |
| `-o` | 切换是否计算主输出对应关系 | 否 |
| `-d` | 切换是否动态添加约束 | 否 |
| `-s` | 切换是否在影响锥内执行局部仿真 | 否 |
| `-e` | 切换是否导出已被否定的内部等价关系 | 否 |
| `-f` | 切换是否导出已证明的内部等价关系 | 否 |
| `-q` | 切换是否在主输出不再是常量候选时退出 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-w` | 切换是否打印寄存器等价关系 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

核对初始状态、约束和坏输出极性。在帧数上限内没有反例仍可能在后面失败。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L117) · [`Abc_CommandSeqSweep2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L1889)

处理函数中出现的符号 · [`Abc_NtkDarSeqSweep2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L1894) · [`Ssw_ManSetDefaultParams`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L1898) · [`Abc_NtkConstrNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L2123)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
