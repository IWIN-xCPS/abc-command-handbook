# `daomap`

[English](../../en/commands/daomap.md)

对扁平与或式网络运行三轮 DAOmap，得到指定宽度的 LUT 网络。可直接提供扁平 BLIF 文件。

![扁平与或式 → 三轮 DAOmap → K 输入 LUT 网络](../figures/daomap.svg)

## 何时用

示例准备步骤 · [`read`](read.md)

## 快速上手

```abc
read examples/pilot.blif
daomap -K 4
print_stats
```

输出示例

```text
pilot                         : i/o =   10/    3  lat =    0  nd =     7  edge =     22  cube =    12  lev = 3
```

## 工作原理

四输入示例中 `nd = 7` 统计映射节点，`cube = 12` 统计这些节点的与或式乘积项。要比较 LUT 数量，看前者或 `-v` 给出的逐轮统计。

一个 K 输入 LUT 能实现至多依赖 K 个叶节点的函数。映射时选择一组局部函数，覆盖输出所需的逻辑。

## 参数

```text
daomap [-K <num>] [-vh] [file.blif]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-K <num>` | LUT 输入数（2 至 6） | 5 |
| `-v` | 切换打印每轮的 LUT 数量和深度 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

固定 K 和输入网络，再对比 LUT 数与层数。多用几张表有时能缩短关键路径。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L106) · [`Abc_CommandDaomap`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcDaomap.c#L756)

处理函数中出现的符号 · [`Io_ReadNetlist`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcDaomap.c#L786) · [`Dao_Map`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcDaomap.c#L798)

[`if`](if.md) · [`&if`](gia-if.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [术语表](../glossary.md)
