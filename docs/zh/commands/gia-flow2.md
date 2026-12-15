# `&flow2`

[English](../../en/commands/gia-flow2.md)

将积之和平衡作为可选综合步骤，再检查目标 LUT 大小下的映射层数。

![积之和 → 可选平衡各项 → 测量映射后的 LUT 深度 · 7 个 LUT 合计接入 24 条边，平均每个 LUT 使用约 3.43 个引脚。](../figures/gia-flow2.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&flow2 -K 4 -b
&ps
```

输出示例

```text
pilot    : i/o =     10/      3  and =      25  lev =    5 (   4.00)  mem = 0.00 MB
Mapping (K=4)  :  lut =      7  edge =      24  lev =    2 (1.67)  mem = 0.00 MB
```

## 工作原理

示例打开 `-b` 后映射为 7 个 LUT、24 条输入边。`24 ÷ 7 ≈ 3.43` 给出平均每个 LUT 实际使用的输入数。

一个 K 输入 LUT 能实现至多依赖 K 个叶节点的函数。映射时选择一组局部函数，覆盖输出所需的逻辑。

## 参数

```text
&flow2 [-KC num] [-btmvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-K num` | LUT 输入数（LUT 大小） | 6 |
| `-C num` | 每个节点的割数 | 8 |
| `-b` | 切换是否在综合时平衡积之和表达式 | 否 |
| `-t` | 切换优化平均层级或最大层级 | 否 |
| `-m` | 切换脚本中是否使用 mfs2 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

固定 K 和输入网络，再对比 LUT 数与层数。多用几张表有时能缩短关键路径。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L111) · [`Abc_CommandAbc9Flow2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L2784)

处理函数中出现的符号 · [`Gia_ManPerformFlow2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L2786) · [`Gia_ManHasMapping`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L2843) · [`Gia_ManAndNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L2843) · [`Gia_ManLevelNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L2843)

[`if`](if.md) · [`&if`](gia-if.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
