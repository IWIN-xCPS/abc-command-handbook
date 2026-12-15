# `cycle`

[English](../../en/commands/cycle.md)

仿真若干周期后把到达的状态设为新初态。AIG 默认使用随机二值输入，`-x` 改用未知值。

![当前状态 → 模拟多个时钟周期 → 把末状态设为新初态](../figures/cycle.svg)

## 何时用

本例在普通工作区的与反相图（AIG）上操作。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md)

## 快速上手

```abc
read examples/flows/bug.blif
strash
cycle -F 2
print_stats
```

输出示例

```text
pipeline                      : i/o =    1/    1  lat =    2  and =      1  lev =  1
```

## 工作原理

两级移位寄存器推进两拍后，初态由这两拍的输入决定。网表仍含两个寄存器，因此只看 `lat` 无法读出新初值。

寄存器输出提供当前状态，寄存器输入定义下一状态。组合部分相同的两个网络仍可能因初值而产生不同轨迹。

## 参数

```text
cycle [-F num] [-xvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-F num` | 仿真的时帧数 | 100 |
| `-x` | 主输入使用未知值 X | 否 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

区分主端口和寄存器边界，保留状态对应关系，并按时序语义复核变换。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L122) · [`Abc_CommandCycle`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L2748)

处理函数中出现的符号 · [`Abc_NtkCycleInitState`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L2755) · [`Abc_NtkCycleInitStateSop`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L2756)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
