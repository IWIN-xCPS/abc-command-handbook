# `&false`

[English](../../en/commands/gia-false.md)

检查长路径是否能被逻辑条件激活，并尝试消除假路径。可限制检查的余量范围和时间。

![长路径 → 检查路径能否被激活 → 尝试消除假路径](../figures/gia-false.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&false -T 1
&ps
```

输出示例

```text
Performed 1 attempts and 0 changes.
pilot    : i/o =     10/      3  and =      20  lev =    7 (   5.33)  mem = 0.00 MB
```

## 工作原理

`1 attempts and 0 changes` 表示做了一次尝试却没有修改电路。若一条路径需要同一信号同时取 0 和 1 才能传递变化，它就是假路径。

沿逻辑路径累计延时可以估算到达时间。要求时间与到达时间之差为裕量，负值提示约束未满足。

## 参数

```text
&false [-ST num] [-vwh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-S num` | 识别假路径时考虑的最大时序余量 | 0 |
| `-T num` | 近似运行时限（秒） | 0 |
| `-v` | 切换详细输出 | 否 |
| `-w` | 切换附加信息输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

先核对时间单位、负载和约束。层数只反映结构，无法代替带库的延时分析。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L109) · [`Abc_CommandAbc9False`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L2625)

处理函数中出现的符号 · [`Gia_ManCheckFalse`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L2627)

[`map`](map.md) · [`print_level`](print_level.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
