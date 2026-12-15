# `icut`

[English](../../en/commands/icut.md)

用 Ivy 枚举跨时序边界的割。调整叶数上限，了解时序重写能覆盖的局部范围。

![寄存器边界 → 用 Ivy 枚举时序割 → 单独统计平凡割](../figures/icut.svg)

## 何时用

本例在普通工作区的与反相图（AIG）上操作。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md)

## 快速上手

```abc
read examples/flows/bug.blif
strash
icut -K 4
```

输出示例

```text
All =      1. Minus =      1. Triv =      2.   Node =      1. Satur =      0.  Time =     0.00 sec
```

## 工作原理

`Node = 1` 表示实际为一个逻辑节点计算了割。`Satur = 0` 表示没有节点触及割存储上限，平凡割则在 `Triv` 中单列。

寄存器输出提供当前状态，寄存器输入定义下一状态。组合部分相同的两个网络仍可能因初值而产生不同轨迹。

## 参数

```text
icut [-K num] [-h]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-K num` | 割输入数（2 ≤ num ≤ 6） | 5 |
| `-h` | 显示命令用法 | — |

## 易错点

区分主端口和寄存器边界，保留状态对应关系，并按时序语义复核变换。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L149) · [`Abc_CommandICut`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L3346)

处理函数中出现的符号 · [`Abc_NtkIvyCuts`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L3350)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
