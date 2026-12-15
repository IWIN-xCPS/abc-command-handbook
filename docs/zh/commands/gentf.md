# `gentf`

[English](../../en/commands/gentf.md)

按输入权值和末尾的阈值构造逻辑，`-W` 指定计算位宽。

![三个权值均为 1 → 统计输入中 1 的个数 → 与阈值 2 比较 · 输入 101 有两位为 1，对应的权值相加正好达到阈值 2，因此多数函数输出 1。](../figures/gentf.svg)

## 何时用

要实现“加权和达到阈值就输出 1”一类逻辑时使用。

## 快速上手

```abc
gentf -W 3 1 1 1 2
print_stats
```

生成文件 · `out.blif`

输出示例

```text
Generating threshold function with 3 inputs and bit-width 3.
Hierarchy reader flattened 16 instances of logic boxes and left 0 black boxes.
TF3_3                         : i/o =    3/    1  lat =    0  nd =    87  edge =    138  cube =    75  lev = 18
```

## 工作原理

本例三个权值都是 1，末尾的 2 是阈值。日志中 `3 inputs` 只统计权值对应的输入。

生成器用尺寸或结构参数构造测试对象。固定输入参数有助于把后续算法的差异与样本变化分开。

## 参数

```text
gentf [-WK num] [-A str] [-vh] <w1> <w2> ... <wn> <thresh>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-W num` | 位宽 | 无 |
| `-K num` | LUT 大小 | 无 |
| `-A str` | 电路架构 | 无 |
| `-v` | **不生效**。不改变输出的详细程度。 | — |
| `-h` | 显示命令用法 | — |

## 易错点

先用小规模参数，确认输出是内存对象还是磁盘文件，并检查覆盖风险。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L73) · [`Abc_CommandGenTF`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L628)

处理函数中出现的符号 · [`Abc_GenThresh`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L630) · [`Cmd_CommandExecute`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L732)

[`read`](read.md) · [`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [术语表](../glossary.md)
