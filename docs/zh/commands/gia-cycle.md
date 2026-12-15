# `&cycle`

[English](../../en/commands/gia-cycle.md)

仿真若干周期，把到达的状态作为新的初始状态。后续可达性结论依赖这个新起点。

![原初始状态 → 仿真 N 个周期 → 用到达状态作为新起点](../figures/gia-cycle.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/flows/bug.blif
strash
&get
&cycle -F 2
&ps
```

输出示例

```text
pipeline : i/o =      1/      1  ff =      2  and =       1  lev =    1 (   0.33)  mem = 0.00 MB
```

## 工作原理

`-F 2` 推进两拍后仍有 `ff = 2`。推进起点保留了寄存器，若要把各帧摊开成组合逻辑，可用 `&frames`。

寄存器输出提供当前状态，寄存器输入定义下一状态。组合部分相同的两个网络仍可能因初值而产生不同轨迹。

## 参数

```text
&cycle [-F num] [-cvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-F num` | 仿真的时帧数 | 10 |
| `-c` | 切换是否使用当前反例中的主输入值 | 否 |
| `-v` | **不生效**。不改变输出的详细程度。 | — |
| `-h` | 显示命令用法 | — |

## 易错点

区分主端口和寄存器边界，保留状态对应关系，并按时序语义复核变换。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L141) · [`Abc_CommandAbc9Cycle`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L4761)

处理函数中出现的符号 · [`Gia_ManDupCycled`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L4798)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
