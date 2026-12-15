# `print_latch`

[English](../../en/commands/print_latch.md)

查看锁存器和寄存器的分布与初始状态。时序变换前后可据此核对状态边界。

![bug.blif 中的两个寄存器 → 初态 qr = 00 → 读取各类初值的数量 · Init0 统计初值为零的寄存器，InitDC 统计没有指定初值的寄存器。](../figures/print_latch.svg)

## 何时用

本例在普通工作区的与反相图（AIG）上操作。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md)

别名与简写 · `plat`

## 快速上手

```abc
read examples/flows/bug.blif
strash
print_latch
```

输出示例

```text
Total latches =     2. Init0 = 2. Init1 = 0. InitDC = 0. Const data = 0.
```

## 工作原理

样例中 `Init0 = 2`，两位状态都从 0 开始。若 `InitDC` 非零，先明确未指定初值的处理方式。

寄存器输出提供当前状态，寄存器输入定义下一状态。组合部分相同的两个网络仍可能因初值而产生不同轨迹。

## 参数

```text
print_latch [-sh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-s` | 切换打印寄存器的强连通分量 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

区分主端口和寄存器边界，保留状态对应关系，并按时序语义复核变换。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L96) · [`Abc_CommandPrintLatch`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L432)

处理函数中出现的符号 · [`Abc_NtkPrintSccs`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L437) · [`Abc_NtkPrintLatch`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L462)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
