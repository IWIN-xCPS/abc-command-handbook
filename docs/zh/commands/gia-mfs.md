# `&mfs`

[English](../../en/commands/gia-mfs.md)

利用局部无关项减少已映射 LUT 的输入或更换依赖信号。先用 `&ps` 确认图上有 LUT 映射。

![LUT 有四个输入 → 对照 x 为 0 和 1 时的函数 → 移除冗余输入引脚 · 若在所有需要关心输出的情况下，固定 x 为 0 和 1 所得的函数都相同，就可以去掉 x 这条线。LUT 本身仍然保留。](../figures/gia-mfs.svg)

## 何时用

本例先把电路映射到查找表（LUT），再使用映射结果。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md) → [`&if`](gia-if.md)

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&if -K 4
&mfs
&ps
```

输出示例

```text
pilot    : i/o =     10/      3  and =      22  lev =    7 (   5.33)  mem = 0.00 MB
Mapping (K=4)  :  lut =      7  edge =      24  lev =    3 (2.00)  mem = 0.00 MB
```

## 工作原理

若改变某根输入线不影响窗口边界上的可观察结果，就可能将它删掉。比较 `edge` 能发现这类收益，即使 `lut` 总数不变。

一个 K 输入 LUT 能实现至多依赖 K 个叶节点的函数。映射时选择一组局部函数，覆盖输出所需的逻辑。

## 参数

```text
&mfs [-WFDMLCN <num>] [-daeblvwh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-W <num>` | 传递扇出锥的层数（num ≥ 0） | 5 |
| `-F <num>` | 跳过高扇出节点所用的扇出数上限（num ≥ 1） | 30 |
| `-D <num>` | 尝试处理的节点最大深度（0 表示不限） | 100 |
| `-M <num>` | 候选窗口的节点数上限（0 表示不限） | 2000 |
| `-L <num>` | 再综合后允许的节点层数最大增量（num ≥ 0） | 0 |
| `-C <num>` | 单次 SAT 求解的冲突数上限（0 表示不限） | 5000 |
| `-N <num>` | 尝试处理的节点数上限（0 表示全部） | 0 |
| `-d` | 切换冗余消除 | 否 |
| `-a` | 在仅优化面积和同时优化面积与边数之间切换 | area+edges |
| `-e` | 切换高强度重代入搜索 | 否 |
| `-b` | 切换保留全部白盒 | 否 |
| `-l` | 切换无关项推导 | 否 |
| `-v` | 切换优化摘要输出 | 否 |
| `-w` | 切换各节点的详细统计 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

固定 K 和输入网络，再对比 LUT 数与层数。多用几张表有时能缩短关键路径。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L79) · [`Abc_CommandAbc9Mfs`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L1388)

处理函数中出现的符号 · [`Sfm_ParSetDefault`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L1392) · [`Gia_ManBufNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L1510) · [`Gia_ManHasMapping`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L1515) · [`Gia_ManLutSizeMax`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L1520) · [`Abc_MfsOptimize`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L1525)

[`if`](if.md) · [`&if`](gia-if.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
