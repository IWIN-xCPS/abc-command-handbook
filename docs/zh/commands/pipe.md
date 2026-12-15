# `pipe`

[English](../../en/commands/pipe.md)

在组合逻辑网络的每个输入插入指定级数的寄存器。比较输出时应计入新增流水线延迟。

![十个输入信号 → 每路增加一个寄存器 → Q 滞后一拍反映 D · 比较输出时需错开一个时钟周期。启动时的采样值取决于新增寄存器的初始值。](../figures/pipe.svg)

## 何时用

示例准备步骤 · [`read`](read.md)

## 快速上手

```abc
read examples/pilot.blif
pipe -L 1
print_stats
```

输出示例

```text
pilot                         : i/o =   10/    3  lat =   10  nd =    24  edge =     39  cube =    29  lev = 7
```

## 工作原理

原网络有 10 个主输入，因此每个输入插入一级寄存器会得到 `lat = 10`。`lev = 7` 仍是组合逻辑层数。

寄存器输出提供当前状态，寄存器输入定义下一状态。组合部分相同的两个网络仍可能因初值而产生不同轨迹。

## 参数

```text
pipe [-L num] [-h]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-L num` | 插入的锁存器数量 | 5 |
| `-h` | 显示命令用法 | — |

## 易错点

区分主端口和寄存器边界，保留状态对应关系，并按时序语义复核变换。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L111) · [`Abc_CommandPipe`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L966)

处理函数中出现的符号 · [`Abc_NtkLatchPipe`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L971)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`dsec`](dsec.md) · [`read`](read.md) · [术语表](../glossary.md)
