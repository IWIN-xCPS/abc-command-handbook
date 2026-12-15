# `&mfs2`

[English](../../en/commands/gia-mfs2.md)

用 SAT 优化并重映射 LUT，默认以不增加原 LUT 深度为前提减少用量。未映射输入会先经过初始映射。

![初始 LUT 映射 → 用 SAT 优化并重新映射 → 在深度限制下减少用量 · 样例仍然是七个 LUT、三层逻辑。尝试缩小覆盖未必能获得收益。](../figures/gia-mfs2.svg)

## 何时用

本例先把电路映射到查找表（LUT），再使用映射结果。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md) → [`&if`](gia-if.md)

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&if -K 4
&mfs2 -K 4
&ps
```

输出示例

```text
pilot    : i/o =     10/      3  and =      22  lev =    7 (   5.33)  mem = 0.00 MB
Mapping (K=4)  :  lut =      7  edge =      24  lev =    3 (2.00)  mem = 0.00 MB
```

## 工作原理

`-d` 先降低深度，再把新深度作为面积回收的上限。`-a` 允许用额外层数换面积，因此不能同时指定这两个选项。

一个 K 输入 LUT 能实现至多依赖 K 个叶节点的函数。映射时选择一组局部函数，覆盖输出所需的逻辑。

## 参数

```text
&mfs2 [-KSNPRWFMCB <num>] [-amcdepAqvwh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-K <num>` | 目标 LUT 输入数（2 ≤ num ≤ 6） | 6 |
| `-S <num>` | 延迟搜索的 LUT 结构大小（1 ≤ num ≤ 3） | 3 |
| `-N <num>` | 延迟搜索使用的割大小（K ≤ num ≤ 10） | 10 |
| `-P <num>` | 延迟搜索的割数（2 ≤ num ≤ 500） | 128 |
| `-R <num>` | 延迟模式的完整迭代次数上限（num ≥ 1） | 1 |
| `-W <num>` | 传递扇出锥的层数（num ≥ 0） | 2 |
| `-F <num>` | 跳过高扇出节点所用的扇出数上限（num ≥ 1） | 30 |
| `-M <num>` | 候选窗口的节点数上限（0 表示不限） | 300 |
| `-C <num>` | 单次 SAT 求解的冲突数上限（0 表示不限） | 5000 |
| `-B <num>` | 结构选择的 SAT 冲突预算（0 表示不限，仍受 -C 约束） | 100 |
| `-a` | 不限制深度，最小化面积（与 -d 不兼容） | — |
| `-m` | 切换返回 LUT 映射 | 是 |
| `-c` | 切换在延迟搜索中使用多个割 | 否 |
| `-d` | 先降低深度，再以所得深度为上限最小化面积 | — |
| `-e` | 切换延迟模式的额外除子搜索（原为 -d） | 否 |
| `-p` | 将延迟搜索限制到 LUT 映射的关键路径（默认） | — |
| `-A` | 在延迟模式中搜索所有节点 | — |
| `-q` | 增加结构选择和最后一轮 SAT/IF 面积优化（-d 已包含） | — |
| `-v` | 切换优化摘要输出 | 否 |
| `-w` | 切换各节点的详细统计 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

固定 K 和输入网络，再对比 LUT 数与层数。多用几张表有时能缩短关键路径。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L81) · [`Abc_CommandAbc9Mfsd`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L1563)

处理函数中出现的符号 · [`Sbd_NtkPerform`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L1565) · [`Sbd_ParSetDefault`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L1568) · [`Gia_ManBufNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L1742)

[`if`](if.md) · [`&if`](gia-if.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
