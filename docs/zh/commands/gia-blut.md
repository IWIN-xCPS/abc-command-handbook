# `&blut`

[English](../../en/commands/gia-blut.md)

按目标 LUT 的输入容量重排逻辑层次。重新映射后再比较 LUT 数量和深度。

![目标 LUT 输入容量 → 重排逻辑层级 → 重新映射并测量深度](../figures/gia-blut.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&blut -K 4
&ps
```

输出示例

```text
pilot    : i/o =     10/      3  and =      20  lev =    5 (   4.00)  mem = 0.00 MB
```

## 工作原理

示例设置四输入目标后得到 20 个 AND、5 层。两个子函数能否放在同一个 LUT 里，取决于它们合计需要多少个不同的输入。

一个 K 输入 LUT 能实现至多依赖 K 个叶节点的函数。映射时选择一组局部函数，覆盖输出所需的逻辑。

## 参数

```text
&blut [-KC num] [-mravh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-K num` | 映射使用的 LUT 大小（2 ≤ K ≤ 6） | 6 |
| `-C num` | 优先割数量上限（1 ≤ C ≤ 8） | 8 |
| `-n` | 源码 · 切换旧版路径 | — |
| `-m` | 切换是否重构多路选择器 | 是 |
| `-r` | 切换是否递归重构 | 是 |
| `-a` | 切换是否以面积为目标重构 | 是 |
| `-v` | 切换详细输出 | 否 |
| `-w` | **不生效**。不会增加诊断信息。 | — |
| `-h` | 显示命令用法 | — |

## 易错点

固定 K 和输入网络，再对比 LUT 数与层数。多用几张表有时能缩短关键路径。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L131) · [`Abc_CommandAbc9BalanceLut`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L2606)

处理函数中出现的符号 · [`Gia_ManBalanceLut`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L2608) · [`Gia_ManLutBalance`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L2609)

[`if`](if.md) · [`&if`](gia-if.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
