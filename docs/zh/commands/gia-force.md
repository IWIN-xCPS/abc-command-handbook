# `&force`

[English](../../en/commands/gia-force.md)

通过 FORCE 迭代调整图对象的一维排列，研究连接跨度随次序的变化。

![初始线性顺序 → 用 FORCE 迭代重排 → 比较连接跨度](../figures/gia-force.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&force -I 2
```

输出示例

```text
i/o =     10/      3  node =       5  obj =      18  mem = 0.00 MB
 1 : Span = 7.300000e+01  Cut =      8  ( 0.00 %)  CutR =      9  Total =     0.00 sec  Sort =     0.00 sec
 2 : Span = 7.300000e+01  Cut =      8  ( 0.00 %)  CutR =      9  Total =     0.00 sec  Sort =     0.00 sec
```

## 工作原理

`Span` 衡量排列中的连接跨度。示例两轮都为 `7.300000e+01`，也就是 73，第二轮没有缩短这一指标。

物理估算需要把逻辑对象与位置、连线或负载对应起来。节点重排可能改变这套对应关系。

## 参数

```text
&force [-I <num>] [-cvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-I num` | 细化迭代次数 | 20 |
| `-c` | 切换是否使用聚类表示 | 是 |
| `-v` | 切换详细输出 | 是 |
| `-h` | 显示命令用法 | — |

## 易错点

核对坐标单位和网表版本。外部工具生成的文件应与本次设计配套。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L88) · [`Abc_CommandAbc9Force`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L1727)

处理函数中出现的符号 · [`For_ManExperiment`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L1766)

[`map`](map.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
