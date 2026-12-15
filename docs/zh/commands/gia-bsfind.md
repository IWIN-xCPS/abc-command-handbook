# `&bsfind`

[English](../../en/commands/gia-bsfind.md)

用仿真和迭代筛选多输出函数的绑定变量集，评估哪些输入适合先在同一 LUT 内分解。

![多输出函数 → 通过仿真细化变量集 → 适合放入 LUT 的绑定变量](../figures/gia-bsfind.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&bsfind -K 4 -B 4 -I 2
```

输出示例

```text
The best Myu 6 was found after considering 12 bound-sets in 2 iterations.  Time =     0.00 sec
```

## 工作原理

`Myu` 衡量绑定变量不同赋值产生多少种不同的剩余函数。示例用两轮考察 12 组，得到的最佳估计为 6。

一个 K 输入 LUT 能实现至多依赖 K 个叶节点的函数。映射时选择一组局部函数，覆盖输出所需的逻辑。

## 参数

```text
&bsfind [-WKBI num] [-vh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-W num` | 仿真使用的字数 | 256 |
| `-K num` | 绑定集变量数（LUT 大小） | 6 |
| `-B num` | 要考虑的最优绑定集数量 | 20 |
| `-I num` | 细化迭代次数 | 10 |
| `-v` | 切换详细信息输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

固定 K 和输入网络，再对比 LUT 数与层数。多用几张表有时能缩短关键路径。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L90) · [`Abc_CommandAbc9BsFind`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L1247)

处理函数中出现的符号 · [`Gia_ManBsFindBest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L1249) · [`Abc_CommandAbc9MulFind`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L1311)

[`if`](if.md) · [`&if`](gia-if.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
