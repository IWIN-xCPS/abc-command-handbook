# `atmap`

[English](../../en/commands/atmap.md)

按位权列数和每列位数描述矩形加法树，用广义并行计数器逐层压缩并统计 LUT 成本。

![每个位权列有八个位 → 压缩位权 1、2、4、8 → 最大和为 120，需七位](../figures/atmap.svg)

## 何时用

要把多行部分积压缩成更少的行时，用它比较不同的计数器方案。

## 快速上手

```abc
atmap -X 4 -Y 8
```

输出示例

```text
GPCs are not listed on the command line. The simplest GPC (full adder) will be used.
Rectangular adder tree (X=4 Y=8 Sum=120 Out=7) mapped with GPC0=3:11:1
Ranks:    6   5   4   3   2   1   0       :    6   5   4   3   2   1   0  LUT6
…
Lev05:    1   1   1   1   1   1   1
Statistics:  GPC0 = 22.  ADD2 = 7.  Total LUT count = 29.  Total time =     0.00 sec
```

## 工作原理

四列位权是 1、2、4、8，每列八个位，最大和为 `8 × 15 = 120`。因此日志中的 `Out=7` 正好能表示最大结果。

一个 K 输入 LUT 能实现至多依赖 K 个叶节点的函数。映射时选择一组局部函数，覆盖输出所需的逻辑。

## 参数

```text
atmap [-X num] [-Y num] [-A num] [-rvh] [GPC ...]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-X <num>` | 不同位权的列数 | -1 |
| `-Y <num>` | 每个位权列的位数 | -1 |
| `-A <num>` | 末级加法器的操作数个数 | 2 |
| `-r` | 每步完成后从第一个广义并行计数器（GPC）重新开始 | 否 |
| `-v` | 切换详细输出 | 是 |
| `-h` | 显示命令用法 | — |

## 易错点

固定 K 和输入网络，再对比 LUT 数与层数。多用几张表有时能缩短关键路径。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L74) · [`Abc_CommandATMap`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L108)

处理函数中出现的符号 · [`Abc_NtkATMap`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L110)

[`if`](if.md) · [`&if`](gia-if.md) · [`print_stats`](print_stats.md) · [术语表](../glossary.md)
