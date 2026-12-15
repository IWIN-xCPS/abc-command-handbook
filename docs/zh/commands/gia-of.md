# `&of`

[English](../../en/commands/gia-of.md)

从未映射的 GIA 搜索 LUT 覆盖，可把优化目标从最大层数切换到平均层数。

![未映射的 GIA → 选择最大或平均深度目标 → 优化 LUT 覆盖](../figures/gia-of.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&of -K 4
&ps
```

输出示例

```text
pilot    : i/o =     10/      3  and =      20  lev =    7 (   5.33)  mem = 0.00 MB
Mapping (K=4)  :  lut =      7  edge =      23  lev =    3 (2.33)  mem = 0.00 MB
```

## 工作原理

本例 `Mapping` 行的 `lev = 3 (2.33)` 表示最深输出经过三层 LUT，三个输出平均经过约 2.33 层。缩短较浅的路径也能改变括号中的数。

一个 K 输入 LUT 能实现至多依赖 K 个叶节点的函数。映射时选择一组局部函数，覆盖输出所需的逻辑。

## 参数

```text
&of [-KCFARLEDNMQ num] [-kmpgtvwh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-K num` | 映射使用的 LUT 大小（2 ≤ K ≤ 6） | 4 |
| `-C num` | 优先割数量上限（1 ≤ C ≤ 32） | 16 |
| `-F num` | 面积流优化轮数 | 3 |
| `-A num` | 精确面积优化轮数 | 4 |
| `-R num` | 延迟放宽比例（num ≥ 0） | 0 |
| `-L num` | 粗化异或和多路器时的扇出上限（num ≥ 2） | 3 |
| `-E num` | 面积与边数的权衡参数（0 ≤ num ≤ 100） | 10 |
| `-D num` | 设置映射延迟约束 | best possible |
| `-N num` | 第一张 LUT 的延迟 | 10 |
| `-M num` | 第二张 LUT 的延迟 | 2 |
| `-Q num` | 快速专用直连边数 | 0 |
| `-e` | 在最少边数和最少节点数之间切换 | 是 |
| `-k` | 切换被映射图的粗化 | 否 |
| `-m` | 切换割最小化 | 否 |
| `-p` | 切换考虑功耗的启发式割选择 | 否 |
| `-g` | 切换生成不带映射的 AIG | 否 |
| `-t` | 在优化平均层数和最大层数之间切换 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-w` | 切换更详细的输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

固定 K 和输入网络，再对比 LUT 数与层数。多用几张表有时能缩短关键路径。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L125) · [`Abc_CommandAbc9Of`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L5110)

处理函数中出现的符号 · [`Of_ManSetDefaultPars`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L5112) · [`Of_ManPerformMapping`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L5113) · [`Gia_ManHasMapping`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L5285)

[`if`](if.md) · [`&if`](gia-if.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
