# `&sif`

[English](../../en/commands/gia-sif.md)

调用 GIA 的 SIF 映射路径，适合与常规 &if 结果按相同器件约束做对照。

![GIA 与器件约束 → 采用 SIF 映射 → 与 &if 对照](../figures/gia-sif.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&sif
&ps
```

输出示例

```text
Combinational delay (2) cannot be improved.
pilot    : i/o =     10/      3  and =      20  lev =    7 (   5.33)  mem = 0.00 MB
```

## 工作原理

示例报告组合延时 2 无法继续改善。检查后续 `&ps` 是否真的出现映射统计行。

一个 K 输入 LUT 能实现至多依赖 K 个叶节点的函数。映射时选择一组局部函数，覆盖输出所需的逻辑。

## 参数

```text
&sif [-K num] [-evh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-K num` | 设置映射的 LUT 宽度 | 6 |
| `-e` | 切换评估模式 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

固定 K 和输入网络，再对比 LUT 数与层数。多用几张表有时能缩短关键路径。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L120) · [`Abc_CommandAbc9Sif`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L4268)

处理函数中出现的符号 · [`Gia_ManSifPerform`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L4270)

[`if`](if.md) · [`&if`](gia-if.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
