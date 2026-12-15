# `&mf`

[English](../../en/commands/gia-mf.md)

用 MF 优先割寻找 LUT 覆盖。可分别调节面积流和局部精确面积的轮数，观察共享结构的代价。

![MF 优先割 → 估算面积流 → 按局部精确面积细化 · 面积流估计把代价均分给两个使用者。精确恢复时还需检查哪些引用真正消失。](../figures/gia-mf.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&mf -K 4
&ps
```

输出示例

```text
pilot    : i/o =     10/      3  and =      20  lev =    7 (   5.33)  mem = 0.00 MB
Mapping (K=4)  :  lut =      7  edge =      22  lev =    3 (2.33)  mem = 0.00 MB
```

## 工作原理

面积流把上游 LUT 的成本分摊给多个使用者。精确面积回收再检查实际引用，只有最后一个使用者改接后，整块 LUT 才能省下。

一个 K 输入 LUT 能实现至多依赖 K 个叶节点的函数。映射时选择一组局部函数，覆盖输出所需的逻辑。

## 参数

```text
&mf [-KCFARLED num] [-akmcgvwh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-K num` | 映射的 LUT 输入数（2 ≤ K ≤ 10） | 6 |
| `-C num` | 优先割数量上限（1 ≤ C ≤ 16） | 8 |
| `-F num` | 面积流优化轮数 | 2 |
| `-A num` | 精确面积优化轮数 | 1 |
| `-R num` | 延迟放宽比例（num ≥ 0） | 0 |
| `-L num` | 粗化异或和多路器时的扇出上限（num ≥ 2） | 3 |
| `-E num` | 面积与边数的权衡参数（0 ≤ num ≤ 100） | 1 |
| `-D num` | 设置映射延迟约束 | best possible |
| `-W num` | 源码 · 设置详细输出限制 `nVerbLimit` | — |
| `-a` | 切换面积优先映射 | 否 |
| `-e` | 在最少边数和最少节点数之间切换 | 是 |
| `-k` | 切换被映射图的粗化 | 是 |
| `-m` | 切换割最小化 | 否 |
| `-c` | 切换面向 CNF 生成的映射 | 否 |
| `-l` | 切换面向文字的映射 | 否 |
| `-g` | 切换生成不带映射的 AIG | 否 |
| `-v` | 切换详细输出 | 否 |
| `-w` | 切换更详细的输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

固定 K 和输入网络，再对比 LUT 数与层数。多用几张表有时能缩短关键路径。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L124) · [`Abc_CommandAbc9Mf`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L4905)

处理函数中出现的符号 · [`Mf_ManSetDefaultPars`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L4910) · [`Mf_ManPerformMapping`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L5060) · [`Abc_CommandAbc9Lf`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L5063) · [`Cnf_DataFree`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L5067)

[`if`](if.md) · [`&if`](gia-if.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
