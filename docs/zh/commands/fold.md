# `fold`

[English](../../en/commands/fold.md)

将单独列出的约束折入时序性质，使后续检查能在约束有效的轨迹上分析坏输出。

![三个输出 → 折入其中一个约束 → 剩下两个受约束目标](../figures/fold.svg)

## 何时用

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`addflop`](addflop.md) → [`constr`](constr.md)

## 快速上手

```abc
read examples/pilot.blif
strash
addflop
constr -N 1
fold
print_stats
```

输出示例

```text
Setting the last 1 POs as constraint outputs.
pilot                         : i/o =   10/    2  lat =    1  and =     23  lev =  8
```

## 工作原理

例中把最后一个输出标记为约束再折入，输出数由 3 减为 2。约束的影响保留在剩余目标的逻辑里。

时序验证从初始寄存器状态出发，沿转移关系检查坏输出。有限帧展开寻找短反例，归纳证明则需要覆盖后续所有步。

## 参数

```text
fold [-cvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-c` | 切换是否在折入时取反约束 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-s` | 切换时序清理 | 是 |
| `-h` | 显示命令用法 | — |

## 易错点

核对初始状态、约束和坏输出极性。在帧数上限内没有反例仍可能在后面失败。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L88) · [`Abc_CommandFold`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L794)

处理函数中出现的符号 · [`Abc_NtkDarFold`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L801) · [`Abc_NtkConstrNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L837)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [`addflop`](addflop.md) · [`constr`](constr.md) · [术语表](../glossary.md)
