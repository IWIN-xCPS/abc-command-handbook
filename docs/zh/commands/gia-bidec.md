# `&bidec`

[English](../../en/commands/gia-bidec.md)

在已有 LUT 映射的 GIA 上用二分解重写逻辑。缺少映射时先运行 `&if`。

![已映射的 LUT 函数 → 拆成两个子函数 → 重组局部逻辑 · 以 f = ab ∨ cd 为例，两个独立乘积送入或门。要统计 LUT，请先重新映射。](../figures/gia-bidec.svg)

## 何时用

本例先把电路映射到查找表（LUT），再使用映射结果。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md) → [`&if`](gia-if.md)

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&if -K 4
&bidec
&ps
```

输出示例

```text
pilot    : i/o =     10/      3  and =      24  lev =    5 (   4.67)  mem = 0.00 MB
```

## 工作原理

二分解尝试把局部函数写成两个子函数的组合。示例返回 24 个 AND、5 层，需再次映射才能获得新 LUT 数。

一个 K 输入 LUT 能实现至多依赖 K 个叶节点的函数。映射时选择一组局部函数，覆盖输出所需的逻辑。

## 参数

```text
&bidec [-vh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-l` | **不生效**。不能用它控制层级更新。 | — |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

固定 K 和输入网络，再对比 LUT 数与层数。多用几张表有时能缩短关键路径。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L158) · [`Abc_CommandAbc9Bidec`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L4139)

处理函数中出现的符号 · [`Gia_ManHasMapping`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L4166) · [`Gia_ManPerformBidec`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L4171)

[`if`](if.md) · [`&if`](gia-if.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
