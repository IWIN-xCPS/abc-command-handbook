# `&kf`

[English](../../en/commands/gia-kf.md)

用 KF 引擎评估宽至十六输入的 LUT。固定割数预算，比较不同宽度对覆盖深度的影响。

![固定割数量预算 → 改变 KF 宽度，上限 16 → 比较 LUT 覆盖深度 · K 为 4 时两种覆盖规模和深度相同，但 KF 多用两条连线。](../figures/gia-kf.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&kf -K 4
&ps
```

输出示例

```text
pilot    : i/o =     10/      3  and =      20  lev =    7 (   5.33)  mem = 0.00 MB
Mapping (K=4)  :  lut =      7  edge =      24  lev =    3 (2.00)  mem = 0.00 MB
```

## 工作原理

同一输入使用 `&jf -K 4` 和 `&kf -K 4` 都是 7 个 LUT、3 层，后者多出两条 LUT 输入边。比较布线需求时可以再看 `edge`。

一个 K 输入 LUT 能实现至多依赖 K 个叶节点的函数。映射时选择一组局部函数，覆盖输出所需的逻辑。

## 参数

```text
&kf [-KCPDW num] [-akmdcgtsvwh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-K num` | 映射的 LUT 输入数（2 ≤ K ≤ 16） | 6 |
| `-C num` | 优先割数量上限（1 ≤ C ≤ 32） | 8 |
| `-P num` | 计算割的进程数（0 ≤ P ≤ 32） | 0 |
| `-D num` | 设置映射延迟约束 | best possible |
| `-W num` | 用 -w 打印函数时的最低出现频次 | 5 |
| `-a` | 切换面积优先映射 | 否 |
| `-e` | 在最少边数和最少节点数之间切换 | 是 |
| `-k` | 切换被映射图的粗化 | 否 |
| `-m` | 切换割最小化 | 否 |
| `-d` | 切换用不相交支持分解（DSD）表示割函数 | 否 |
| `-c` | 切换面向 CNF 生成的映射 | 否 |
| `-g` | 切换生成不带映射的 AIG | 否 |
| `-t` | 切换使用哈希表计算割 | 否 |
| `-s` | 切换简化的割计算方法 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-w` | 切换更详细的输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

固定 K 和输入网络，再对比 LUT 数与层数。多用几张表有时能缩短关键路径。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L122) · [`Abc_CommandAbc9Kf`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L4494)

处理函数中出现的符号 · [`Kf_ManSetDefaultPars`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L4496) · [`Kf_ManPerformMapping`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L4497)

[`if`](if.md) · [`&if`](gia-if.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
