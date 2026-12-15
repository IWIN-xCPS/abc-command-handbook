# `ssweep`

[English](../../en/commands/ssweep.md)

用 k 步归纳检验并合并时序 AIG 中的等价信号，可分别设置初始前缀和归纳深度。

![初始前缀 → 用 k 步归纳检查相等关系 → 证明后合并](../figures/ssweep.svg)

## 何时用

本例在普通工作区的与反相图（AIG）上操作。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md)

别名与简写 · `ssw`

## 快速上手

```abc
read examples/flows/safe.blif
strash
ssweep -F 1
print_stats
```

输出示例

```text
interlock                     : i/o =    1/    1  lat =    0  and =      0  lev =  0
```

## 工作原理

示例中两个寄存器若要同时置位，`en` 必须在同一拍同时为 0 和 1。从初态 `00` 出发坏输出恒为 0，因而寄存器和与节点都能删去。

时序验证从初始寄存器状态出发，沿转移关系检查坏输出。有限帧展开寻找短反例，归纳证明则需要覆盖后续所有步。

## 参数

```text
ssweep [-PQNFL <num>] [-lrfetvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-P num` | 分区大小上限，0 表示不分区 | 0 |
| `-Q num` | 分区重叠量，0 表示不重叠 | 0 |
| `-N num` | 作为前缀的时间帧数 | 0 |
| `-F num` | 归纳帧数，1 表示简单归纳 | 1 |
| `-I num` | 源码 · 设置最大蕴含数，须为正数 | — |
| `-L num` | 考虑的逻辑层数上限，0 表示全部层 | 0 |
| `-i` | 源码 · 切换使用蕴含关系 | — |
| `-r` | 切换 AIG 改写 | 否 |
| `-f` | 切换 FRAIG 化简（组合 SAT 扫描） | 否 |
| `-l` | 切换是否只计算寄存器对应关系 | 否 |
| `-e` | 切换是否将蕴含关系写成断言 | 否 |
| `-t` | 切换是否使用独热约束 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

核对初始状态、约束和坏输出极性。在帧数上限内没有反例仍可能在后面失败。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L116) · [`Abc_CommandSeqSweep`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L1695)

处理函数中出现的符号 · [`Abc_NtkDarSeqSweep`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L1700)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
