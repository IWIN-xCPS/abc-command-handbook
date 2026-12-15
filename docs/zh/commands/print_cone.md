# `print_cone`

[English](../../en/commands/print_cone.md)

在含寄存器的网络中逐帧查看各输出的影响锥，定位跨周期依赖的状态位。

![第 k 帧输出 → 跨寄存器回溯 → 依赖的早期状态](../figures/print_cone.svg)

## 何时用

本例在普通工作区的与反相图（AIG）上操作。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md)

别名与简写 · `pcon`

## 快速上手

```abc
read examples/flows/bug.blif
strash
print_cone
```

输出示例

```text
The format of this print-out: For each PO, x:a b=c+d+e, where
- x is the time-frame counting back from the PO
- a is the total number of registers in the COI of the PO so far
…
- e is the number of registers in b in common with other time-frames
    PO   0  0:2 2=2+0+0  1:2 1=0+1+0
```

## 工作原理

读每个输出的分帧统计时，注意本帧新增的状态位。继续向前追踪这些位的下一状态逻辑。

输入输出、逻辑节点和层数描述不同维度。先确认电路表示，再选择要比较的字段。

## 参数

```text
print_cone [-h]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-l` | 源码 · 仅切换 `fUseLibrary`，未见后续使用 | — |
| `-h` | 显示命令用法 | — |

## 易错点

`and` 数与映射后的 `nd` 数口径不同。结构统计也无法证明功能等价。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L118) · [`Abc_CommandPrintCone`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L1611)

处理函数中出现的符号 · [`Abc_NtkDarPrintCone`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L1643)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`print_level`](print_level.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
