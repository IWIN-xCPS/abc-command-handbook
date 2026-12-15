# `&addflop`

[English](../../en/commands/gia-addflop.md)

为纯组合图增加一个下一状态恒为零的寄存器，方便测试要求时序输入的流程。已有寄存器时跳过。

![组合图 → 增设 D 恒为零的寄存器 → 时序测试用例 · 新增状态位固定为零，原输出路径不会多出一个周期。](../figures/gia-addflop.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&addflop
&ps
```

输出示例

```text
pilot    : i/o =     10/      3  ff =      1  and =      20  lev =    7 (   4.00)  mem = 0.00 MB
```

## 工作原理

这里 `ff` 变成 1，组合逻辑仍有 20 个 AND。新增的状态位没有把任何原输出延后一拍。

寄存器输出提供当前状态，寄存器输入定义下一状态。组合部分相同的两个网络仍可能因初值而产生不同轨迹。

## 参数

```text
&addflop [-vh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-v` | **不生效**。不改变输出的详细程度。 | — |
| `-h` | 显示命令用法 | — |

## 易错点

区分主端口和寄存器边界，保留状态对应关系，并按时序语义复核变换。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L142) · [`Abc_CommandAbc9AddFlop`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L4824)

处理函数中出现的符号 · [`Gia_ManDupAddFlop`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L4826)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
