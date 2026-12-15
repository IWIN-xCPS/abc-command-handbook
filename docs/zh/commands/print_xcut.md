# `print_xcut`

[English](../../en/commands/print_xcut.md)

计算遍历网络时跨越已处理与未处理部分的截面规模，用于估计中间需要保留的信号量。

![按顺序处理逻辑 → 保留后续仍要用的信号 → pilot 中的存活峰值 · 直到最后一个使用者被访问，信号才不再存活。即使电路相同，改变遍历顺序也可能改变峰值。](../figures/print_xcut.svg)

## 何时用

本例在普通工作区的与反相图（AIG）上操作。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md)

## 快速上手

```abc
read examples/pilot.blif
strash
print_xcut
```

输出示例

```text
Max cross cut size =      3.  Ratio =   8.82 %
```

## 工作原理

某节点已算出，但还有未处理的使用者时，需要保留它的结果。示例遍历的峰值为 3。

输入输出、逻辑节点和层数描述不同维度。先确认电路表示，再选择要比较的字段。

## 参数

```text
print_xcut [-h]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-l` | 源码 · 仅切换 `fUseLibrary`，未见后续使用 | — |
| `-h` | 显示命令用法 | — |

## 易错点

`and` 数与映射后的 `nd` 数口径不同。结构统计也无法证明功能等价。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L116) · [`Abc_CommandPrintXCut`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L1437)

处理函数中出现的符号 · [`Abc_NtkCrossCut`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L1443)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`print_level`](print_level.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
