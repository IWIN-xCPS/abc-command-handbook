# `&flow`

[English](../../en/commands/gia-flow.md)

交替执行综合和 LUT 映射。可让流程优化平均延迟，并选择是否调用 `mfs2`。

![逻辑综合 → 映射到 LUT → 核对两种深度 · pilot 的两种深度采用不同计量单位。一个 LUT 可以覆盖多层与节点。](../figures/gia-flow.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&flow -K 4
&ps
```

输出示例

```text
pilot    : i/o =     10/      3  and =      25  lev =    5 (   4.33)  mem = 0.00 MB
Mapping (K=4)  :  lut =      7  edge =      24  lev =    2 (1.67)  mem = 0.00 MB
```

## 工作原理

示例中 `lev` 出现两次。第一行的 5 是 AIG 深度，`Mapping` 行的 2 才是最长路径经过的 LUT 数。

一个 K 输入 LUT 能实现至多依赖 K 个叶节点的函数。映射时选择一组局部函数，覆盖输出所需的逻辑。

## 参数

```text
&flow [-KC num] [-tmvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-K num` | LUT 输入数（LUT 大小） | 6 |
| `-C num` | 每个节点的割数 | 8 |
| `-t` | 切换优化平均延迟或最大延迟 | 否 |
| `-m` | 切换脚本中是否使用 mfs2 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

固定 K 和输入网络，再对比 LUT 数与层数。多用几张表有时能缩短关键路径。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L110) · [`Abc_CommandAbc9Flow`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L2703)

处理函数中出现的符号 · [`Gia_ManPerformFlow`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L2705) · [`Gia_ManHasMapping`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L2758) · [`Gia_ManAndNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L2758) · [`Gia_ManLevelNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L2758)

[`if`](if.md) · [`&if`](gia-if.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
