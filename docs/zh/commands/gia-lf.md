# `&lf`

[English](../../en/commands/gia-lf.md)

用 LF 引擎交替评估 LUT 的共享面积和实际引用成本。可开割拆分或额外多路器候选观察结果。

![候选 LUT 割 → 估算共享面积 → 按引用次数重估代价](../figures/gia-lf.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&lf -K 4
&ps
```

输出示例

```text
pilot    : i/o =     10/      3  and =      20  lev =    7 (   5.33)  mem = 0.00 MB
Mapping (K=4)  :  lut =      7  edge =      22  lev =    3 (2.33)  mem = 0.00 MB
```

## 工作原理

重复比较时要从未映射的图开始。若提示 `Current AIG has mapping`，可用 `&st` 清除覆盖，或重新载入原图以保持起点相同。

一个 K 输入 LUT 能实现至多依赖 K 个叶节点的函数。映射时选择一组局部函数，覆盖输出所需的逻辑。

## 参数

```text
&lf [-KCFARLEDM num] [-kmupstgvwh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-K num` | 映射的 LUT 输入数（2 ≤ K ≤ 13） | 6 |
| `-C num` | 优先割数量上限（1 ≤ C ≤ 32） | 8 |
| `-F num` | 面积流优化轮数 | 4 |
| `-A num` | 精确面积优化轮数 | 1 |
| `-R num` | 延迟放宽比例（num ≥ 0） | 0 |
| `-L num` | 粗化异或和多路器时的扇出上限（num ≥ 2） | 3 |
| `-E num` | 面积与边数的权衡参数（0 ≤ num ≤ 100） | 1 |
| `-D num` | 设置映射延迟约束 | best possible |
| `-W num` | 源码 · 设置详细输出限制 `nVerbLimit` | — |
| `-M num` | 求余因子时的 LUT 输入数（0 ≤ num ≤ 100） | 0 |
| `-e` | 在最少边数和最少节点数之间切换 | 是 |
| `-k` | 切换被映射图的粗化 | 是 |
| `-m` | 切换割最小化 | 否 |
| `-u` | 切换使用额外的多路器 | 否 |
| `-p` | 切换考虑功耗的启发式割选择 | 否 |
| `-s` | 切换生成不带映射的 AIG | 否 |
| `-t` | 在优化平均层数和最大层数之间切换 | 否 |
| `-g` | 切换割拆分 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-w` | 切换更详细的输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

固定 K 和输入网络，再对比 LUT 数与层数。多用几张表有时能缩短关键路径。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L123) · [`Abc_CommandAbc9Lf`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L4660)

处理函数中出现的符号 · [`Lf_ManSetDefaultPars`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L4665) · [`Gia_ManHasMapping`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L4834) · [`Lf_ManPerformMapping`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L4854)

[`if`](if.md) · [`&if`](gia-if.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
