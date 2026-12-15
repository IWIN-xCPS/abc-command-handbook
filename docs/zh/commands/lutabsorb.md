# `lutabsorb`

[English](../../en/commands/lutabsorb.md)

只有合并后的所有用户都能放入目标 LUT 时，才把多扇出 LUT 吸收到各个用户中。

![x = a∧b，f(x,c,d,e) → 展开为 a,b,c,d,e → 五个输入超过 K = 4 · 去掉 x 会同时暴露 a 和 b。若不能进一步化简，剩下的 LUT 就会多需要一个输入。](../figures/lutabsorb.svg)

## 何时用

本例使用普通工作区中已映射到查找表的网络。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`if`](if.md)

## 快速上手

```abc
read examples/pilot.blif
strash
if -K 4
lutabsorb -K 4
print_stats
```

输出示例

```text
lutabsorb: K=4 M=8 R=1  nodes 7 -> 7 (-0)
pilot                         : i/o =   10/    3  lat =    0  nd =     7  edge =     24  aig  =    22  lev = 3
```

## 工作原理

例如要把 `x = ab` 吸收到一个四输入 LUT 的用户 `f(x,c,d,e)` 中，直接展开会需要五个输入。在没有额外化简时，仅这一个用户就会阻止吸收。

一个 K 输入 LUT 能实现至多依赖 K 个叶节点的函数。映射时选择一组局部函数，覆盖输出所需的逻辑。

## 参数

```text
lutabsorb [-KMR num] [-vh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-K num` | 吸收后允许的最大 LUT 大小 | 4 |
| `-M num` | 候选节点的最大扇出数 | 8 |
| `-R num` | 执行轮数 | 1 |
| `-v` | 切换详细信息输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

固定 K 和输入网络，再对比 LUT 数与层数。多用几张表有时能缩短关键路径。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L92) · [`Abc_CommandLutAbsorb`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L150)

处理函数中出现的符号 · [`Abc_MinInt`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L155) · [`Abc_NtkToAig`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L226) · [`Abc_NtkGetFaninMax`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L231) · [`Abc_NtkLutAbsorb`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L235)

[`if`](if.md) · [`&if`](gia-if.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
