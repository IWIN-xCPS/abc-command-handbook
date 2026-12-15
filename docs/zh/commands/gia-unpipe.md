# `&unpipe`

[English](../../en/commands/gia-unpipe.md)

尝试移除流水寄存器得到组合图。只有符合流水结构假设时才适合用该结果比较组合逻辑。

![流水级 → 尝试移除级间寄存器 → 检查组合逻辑](../figures/gia-unpipe.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/flows/bug.blif
strash
&get
&unpipe
&ps
```

输出示例

```text
pipeline : i/o =      1/      1  and =       0  lev =    0 (   0.00)  mem = 0.00 MB
```

## 工作原理

寄存器边界决定输入和输出的拍数对应。移除后按相应的周期偏移比较结果。示例移除移位流水线后，`&ps` 显示 `and = 0` 和 `lev = 0`，输入直接传到输出。

寄存器输出提供当前状态，寄存器输入定义下一状态。组合部分相同的两个网络仍可能因初值而产生不同轨迹。

## 参数

```text
&unpipe [-vh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

区分主端口和寄存器边界，保留状态对应关系，并按时序语义复核变换。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L145) · [`Abc_CommandAbc9Unpipeline`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L5007)

处理函数中出现的符号 · [`Gia_ManDupUnpipeline`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L5009)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
