# `&flow3`

[English](../../en/commands/gia-flow3.md)

执行默认启用 `mfs2` 的综合映射流程。选择使用 LUT 库时须先用 `read_lut` 载入。

![综合与映射 → 默认启用 mfs2 优化 → 重新评估 LUT 覆盖 · 相比 &flow，内部与节点从 25 减为 22，但 LUT 数和 LUT 深度不变。](../figures/gia-flow3.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&flow3 -K 4
&ps
```

输出示例

```text
pilot    : i/o =     10/      3  and =      22  lev =    5 (   4.00)  mem = 0.00 MB
Mapping (K=4)  :  lut =      7  edge =      24  lev =    2 (1.67)  mem = 0.00 MB
```

## 工作原理

与 `&flow -K 4` 相比，示例 AIG 从 25 个 AND 减到 22 个，两者却都映射成 7 个 LUT、2 层。比较目标芯片上的规模应看映射行。

一个 K 输入 LUT 能实现至多依赖 K 个叶节点的函数。映射时选择一组局部函数，覆盖输出所需的逻辑。

## 参数

```text
&flow3 [-KC num] [-btmlvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-K num` | LUT 输入数（LUT 大小） | 6 |
| `-C num` | 每个节点的割数 | 8 |
| `-b` | 切换是否在综合时平衡积之和表达式 | 否 |
| `-t` | 切换优化平均层级或最大层级 | 否 |
| `-m` | 切换脚本中是否使用 mfs2 | 是 |
| `-l` | 切换是否使用已载入的 LUT 库 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

固定 K 和输入网络，再对比 LUT 数与层数。多用几张表有时能缩短关键路径。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L112) · [`Abc_CommandAbc9Flow3`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L2870)

处理函数中出现的符号 · [`Gia_ManPerformFlow3`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L2872)

[`if`](if.md) · [`&if`](gia-if.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
