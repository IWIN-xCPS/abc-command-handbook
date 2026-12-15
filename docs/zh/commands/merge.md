# `merge`

[English](../../en/commands/merge.md)

按拓扑距离、支撑与扇出条件寻找适合配对的 LUT。配对候选可供评估打包机会。

![各个 LUT → 检查支撑与扇出 → 可配对的 LUT](../figures/merge.svg)

## 何时用

本例使用普通工作区中已映射到查找表的网络。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`if`](if.md)

## 快速上手

```abc
read examples/pilot.blif
strash
if -K 4
merge
```

输出示例

```text
Mergable LUTs =      7. Total cands =      0. Deriving graph =     0.00 sec
GRAPH: Nodes =      0. Edges =      0.  Pairs =      0.  Solving =     0.00 sec
Memory usage stats:  Preprocessing = 0.00 MB.  Solving = 0.00 MB.
```

## 工作原理

`Mergable LUTs = 7` 只表示七个 LUT 进入筛选。`Total cands = 0` 说明没有任何一对同时满足条件，因此最后 `Pairs = 0`。

一个 K 输入 LUT 能实现至多依赖 K 个叶节点的函数。映射时选择一组局部函数，覆盖输出所需的逻辑。

## 参数

```text
merge [-NSDLF <num>] [-scwvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-N <num>` | 合并时的最大 LUT 大小（num > 1） | 5 |
| `-S <num>` | 合并后的最大总支撑规模（num > 1） | 5 |
| `-D <num>` | 最大距离，按 LUT 数量计算（num > 0） | 3 |
| `-L <num>` | 最大层级差（num ≥ 0） | 2 |
| `-F <num>` | 停止遍历的扇出数阈值（num > 0） | 100 |
| `-s` | 切换是否使用支撑集不相交的节点 | 否 |
| `-c` | 切换是否将传递扇入或传递扇出中的节点作为候选 | 否 |
| `-v` | 切换优化摘要输出 | 是 |
| `-w` | 切换各节点的详细统计 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

固定 K 和输入网络，再对比 LUT 数与层数。多用几张表有时能缩短关键路径。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L126) · [`Abc_CommandMerge`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L1574)

处理函数中出现的符号 · [`Abc_NtkLutMerge`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L1580)

[`if`](if.md) · [`&if`](gia-if.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
