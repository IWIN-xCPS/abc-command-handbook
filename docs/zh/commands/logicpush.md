# `logicpush`

[English](../../en/commands/logicpush.md)

在逻辑网络中移动局部计算以减小原有分解对后续映射的影响，用 `-K` 设置目标 LUT 宽度。

![相邻 LUT 函数 → 移动局部计算 → 重新划分 LUT 输入集 · 移动计算后，相邻 LUT 所需的输入集合可能改变，即便 LUT 总数没有减少。](../figures/logicpush.svg)

## 何时用

本例使用普通工作区中已映射到查找表的网络。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`if`](if.md)

## 快速上手

```abc
read examples/pilot.blif
strash
if -K 4
logicpush -K 4
print_stats
```

输出示例

```text
Saved 0 nodes after 1 pushes.
pilot                         : i/o =   10/    3  lat =    0  nd =     7  edge =     24  cube =    13  lev = 3
```

## 工作原理

`Saved 0 nodes after 1 pushes` 说明移动了一次计算位置，但节点数没有下降。移动可能改变每个 LUT 的输入集合，是否受益还要看后续映射。

一个 K 输入 LUT 能实现至多依赖 K 个叶节点的函数。映射时选择一组局部函数，覆盖输出所需的逻辑。

## 参数

```text
logicpush [-K num] [-vh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-K <num>` | 映射使用的 LUT 大小 | 4 |
| `-v` | 切换优化摘要输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

固定 K 和输入网络，再对比 LUT 数与层数。多用几张表有时能缩短关键路径。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L125) · [`Abc_CommandLogicPush`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L1506)

处理函数中出现的符号 · [`Abc_NtkOptPush`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L1508) · [`Abc_MaxInt`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L1549) · [`Abc_NtkGetFaninMax`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L1549) · [`Abc_NtkToSop`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L1550)

[`if`](if.md) · [`&if`](gia-if.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
