# `print_sharing`

[English](../../en/commands/print_sharing.md)

统计不同组合输出的传递扇入锥中共用的节点。共享越多，独立优化每个输出越容易重复计算。

![给三个输出编号 → 找出共享节点 ab → 按输出对统计共享节点数 · match 和 mux 都复用了 a ∧ b。parity 与它们共享部分输入，但不共享内部与节点。](../figures/print_sharing.svg)

## 何时用

本例在普通工作区的与反相图（AIG）上操作。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md)

## 快速上手

```abc
read examples/pilot.blif
strash
print_sharing
```

输出示例

```text
Statistics about sharing of logic nodes among the CO pairs.
(CO1,CO2)=NumShared : (0,1)=1 (0,2)=0 (1,2)=0
```

## 工作原理

把两个输出各自可达的节点取交集。交集越大，单独改动一侧时能释放的独占节点往往越少。

输入输出、逻辑节点和层数描述不同维度。先确认电路表示，再选择要比较的字段。

## 参数

```text
print_sharing [-h]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-l` | 源码 · 仅切换 `fUseLibrary`，未见后续使用 | — |
| `-h` | 显示命令用法 | — |

## 易错点

`and` 数与映射后的 `nd` 数口径不同。结构统计也无法证明功能等价。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L115) · [`Abc_CommandPrintSharing`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L1385)

处理函数中出现的符号 · [`Abc_NtkPrintSharing`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L1391)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`print_level`](print_level.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
