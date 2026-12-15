# `&divide`

[English](../../en/commands/gia-divide.md)

按逻辑层切成两部分并写出 AIG 文件。后端断言要求恰好两部分，零层级参数会自动选中间层。

![分层 GIA → 沿一个逻辑层切分 → 两个 AIG 文件 · 第 3 层的十条边界信号成为两个文件之间的接口，重新连接时要保持顺序。](../figures/gia-divide.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&divide -P 2
```

生成文件 · `examples/pilot_part0.aig` · `examples/pilot_part1.aig`

输出示例

```text
Dividing at level 3 (total levels = 7).  Found 10 nodes at the cut
Part 0: PI = 10, PO = 10, AND = 12, written to examples/pilot_part0.aig
Part 1: PI = 10, PO = 3, AND = 8, written to examples/pilot_part1.aig
```

## 工作原理

本例在第 3 层切开，切面上有 10 个信号。第一部分的 10 个输出要按位置接到第二部分的 10 个输入，才能还原原来的 3 个输出。

划分把大问题切成较小的锥或分区。跨区共享节点和边界信号决定各分区怎样重新连接。

## 参数

```text
&divide [-P num] [-L num] [-vh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-P num` | 划分的部分数 | 2 |
| `-L num` | 切分层级（0 表示自动选择中间层） | 0 |
| `-v` | **不生效**。不改变输出的详细程度。 | — |
| `-h` | 显示命令用法 | — |

## 易错点

示例会在输入文件旁写出两个分区文件。再次运行前请保存需要保留的分区。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L172) · [`Abc_CommandAbc9Divide`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L5111)

处理函数中出现的符号 · [`Gia_ManDupSplit`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L5113)

[`print_io`](print_io.md) · [`print_stats`](print_stats.md) · [`cec`](cec.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
