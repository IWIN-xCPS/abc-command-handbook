# `&srm2`

[English](../../en/commands/gia-srm2.md)

在已有等价关系的图中只保留跨两个分区的关系，构造用于比较两部分的推测归约模型。

![图的两个分区 → 保留跨分区对应关系 → 归约后的比较模型](../figures/gia-srm2.svg)

## 何时用

比较两个分区时，用它把注意力集中在跨分区的候选等价关系上。

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
&srm2 sideA.aig sideB.aig
```

## 工作原理

只选跨分区关系时，两侧内部的同类节点不会自动成为比较目标。先核实分区边界。

时序验证从初始寄存器状态出发，沿转移关系检查坏输出。有限帧展开寻找短反例，归纳证明则需要覆盖后续所有步。

## 参数

```text
&srm2 [-abvh] <PartA_FileName> <PartB_FileName>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-a` | 切换仅使用 A 部分的锁存器 | 否 |
| `-b` | 切换仅使用 B 部分的锁存器 | 否 |
| `-v` | **不生效**。不改变输出的详细程度。 | — |
| `-h` | 显示命令用法 | — |

## 易错点

核对初始状态、约束和坏输出极性。在帧数上限内没有反例仍可能在后面失败。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L133) · [`Abc_CommandAbc9Srm2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L3374)

处理函数中出现的符号 · [`Gia_ManDup`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L3420) · [`Gia_ManFilterEquivsForSpeculation`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L3428) · [`Gia_ManSpecReduce`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L3435) · [`Gia_ManSeqStructSweep`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L3439) · [`Gia_AigerWrite`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L3442)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [术语表](../glossary.md)
