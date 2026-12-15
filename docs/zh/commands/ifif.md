# `ifif`

[English](../../en/commands/ifif.md)

从已有逻辑节点边界评估 LUT 簇或级联结构。节点最大扇入必须能装入当前 LUT 库，线延迟须低于库中的引脚总延迟。

![LUT 与连线延迟 → 评估 LUT 簇 → 识别关键输出 · 延迟达到最大值 90% 或更高的输出都计入关键输出数。](../figures/ifif.svg)

## 何时用

本例使用普通工作区中已映射到查找表的网络。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`if`](if.md)

## 快速上手

```abc
read examples/pilot.blif
strash
if -K 4
ifif -N 2 -v
```

输出示例

```text
Running mapper into LUT structures with the following parameters:
Pin+Wire: { 1.00 1.00 1.00 1.00 }  Wire 0.50  Degree 2  Type: Cluster
Critical delay  2.50. Critical outputs 33.33 %
```

## 工作原理

`Critical outputs` 统计延迟至少为最大值 90% 的输出。示例最大延迟为 2.50，三个输出中有一个达到 2.25，因此显示 33.33%。

一个 K 输入 LUT 能实现至多依赖 K 个叶节点的函数。映射时选择一组局部函数，覆盖输出所需的逻辑。

## 参数

```text
ifif [-DNcvwh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-D float` | 线延迟（应小于 LUT 延迟） | 0.50 |
| `-N num` | LUT 结构的阶数 | 0 |
| `-c` | 在 LUT 级联和 LUT 簇之间切换 | cluster |
| `-v` | 切换详细输出 | 否 |
| `-w` | 切换更详细的输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

固定 K 和输入网络，再对比 LUT 数与层数。多用几张表有时能缩短关键路径。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L107) · [`Abc_CommandIfif`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L2379)

处理函数中出现的符号 · [`Abc_NtkPerformIfif`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L2381) · [`Abc_NtkGetFaninMax`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L2453)

[`if`](if.md) · [`&if`](gia-if.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
