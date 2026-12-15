# `&jf`

[English](../../en/commands/gia-jf.md)

用 JF 引擎在最多八输入的 LUT 上做割映射。默认偏向面积，输入不能含屏障缓冲器。

![LUT 输入数至多为 8 → 用 JF 评估割 → 优先优化面积的覆盖 · 本例 LUT 最多容纳四个输入，实际每个 LUT 平均使用 3.14 个输入。](../figures/gia-jf.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&jf -K 4
&ps
```

输出示例

```text
pilot    : i/o =     10/      3  and =      20  lev =    7 (   5.33)  mem = 0.00 MB
Mapping (K=4)  :  lut =      7  edge =      22  lev =    3 (2.33)  mem = 0.00 MB
```

## 工作原理

示例的 `edge = 22` 和 `lut = 7` 给出平均每块约 3.14 个输入。`-K 4` 规定每块的上限，允许同时使用更窄的割。

一个 K 输入 LUT 能实现至多依赖 K 个叶节点的函数。映射时选择一组局部函数，覆盖输出所需的逻辑。

## 参数

```text
&jf [-KCDW num] [-akmdcgvwh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-K num` | 映射的 LUT 输入数（2 ≤ K ≤ 8） | 6 |
| `-C num` | 优先割数量上限（1 ≤ C ≤ 16） | 8 |
| `-D num` | 设置映射延迟约束 | best possible |
| `-W num` | 用 -w 打印函数时的最低出现频次 | 5 |
| `-a` | 切换面积优先映射 | 是 |
| `-e` | 在最少边数和最少节点数之间切换 | 是 |
| `-k` | 切换被映射图的粗化 | 否 |
| `-m` | 切换割最小化 | 否 |
| `-d` | 切换用不相交支持分解（DSD）表示割函数 | 否 |
| `-c` | 切换面向 CNF 生成的映射 | 否 |
| `-g` | 切换生成不带映射的 AIG | 否 |
| `-v` | 切换详细输出 | 否 |
| `-w` | 切换更详细的输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

固定 K 和输入网络，再对比 LUT 数与层数。多用几张表有时能缩短关键路径。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L121) · [`Abc_CommandAbc9Jf`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L4334)

处理函数中出现的符号 · [`Jf_ManSetDefaultPars`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L4339) · [`Gia_ManBufNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L4433) · [`Sdm_ManCanRead`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L4444) · [`Jf_ManPerformMapping`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L4450)

[`if`](if.md) · [`&if`](gia-if.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
