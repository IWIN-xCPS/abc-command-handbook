# `lutmin`

[English](../../en/commands/lutmin.md)

从全局 BDD 折叠出发做分解，以减少 FPGA 所需 LUT 数。实现支持四到六输入 LUT。

![全局 BDD → 按 K = 4…6 分解 → 核对 LUT 数量](../figures/lutmin.svg)

## 何时用

本例在普通工作区的与反相图（AIG）上操作。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md)

## 快速上手

```abc
read examples/pilot.blif
strash
lutmin -K 4
print_stats
```

输出示例

```text
pilot                         : i/o =   10/    3  lat =    0  nd =     8  edge =     29  bdd  =    31  lev = 3
```

## 工作原理

试例 `-K 4` 得到 8 个逻辑节点、3 层。相同输入经 `if -K 4` 得到 7 个节点、3 层，可见改变分解算法未必会进一步省下 LUT。

一个 K 输入 LUT 能实现至多依赖 K 个叶节点的函数。映射时选择一组局部函数，覆盖输出所需的逻辑。

## 参数

```text
lutmin [-K <num>] [-rvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-K <num>` | 映射使用的 LUT 大小（帮助标注 num ≥ 2，当前后端要求 4–6） | 4 |
| `-r` | 切换是否重排 BDD 变量 | 是 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

固定 K 和输入网络，再对比 LUT 数与层数。多用几张表有时能缩短关键路径。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L95) · [`Abc_CommandLutmin`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L560)

处理函数中出现的符号 · [`Abc_NtkLutmin`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L562)

[`if`](if.md) · [`&if`](gia-if.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
