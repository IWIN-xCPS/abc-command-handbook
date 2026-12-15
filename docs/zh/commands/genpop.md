# `genpop`

[English](../../en/commands/genpop.md)

用计数型 LUT 构造级联网络，研究输入中 1 的个数如何分阶段编码。

![十个输入位 → 统计其中的五个 1 → 将计数编码为二进制 · 输入中 1 的个数可以从 0 到 10。覆盖全部十一种结果只需四个输出位，图中这组输入的结果为 5。](../figures/genpop.svg)

## 何时用

要统计输入里有多少位为 1，可以用它观察计数器如何逐级合并结果。

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
genpop -N 10 -K 6 pop.v
```

## 工作原理

十个输入的置位计数有 0 至 10 共十一种结果，至少需四位二进制数。`-K 6` 规定的是每个 LUT 的输入宽度。

生成器用尺寸或结构参数构造测试对象。固定输入参数有助于把后续算法的差异与样本变化分开。

## 参数

```text
genpop [-NK num] [-vh] <file.v>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-N <num>` | 支持集中的变量数 | 10 |
| `-K <num>` | 每个 LUT 的输入数 | 6 |
| `-v` | 打印详细信息 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

先用小规模参数，确认输出是内存对象还是磁盘文件，并检查覆盖风险。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L75) · [`Abc_CommandGenPop`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L818)

处理函数中出现的符号 · [`Abc_NtkLutCascadeFromPopcountLuts`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L820)

[`read`](read.md) · [`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [术语表](../glossary.md)
