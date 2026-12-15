# `supercl`

[English](../../en/commands/supercl.md)

为同一段逻辑准备多种等价结构，让 LUT 映射器有更多划分方式可以选。

![LUT 宽度 4、割上限 8 → 检查候选结构层数 → 此例会导致进程中止](../figures/supercl.svg)

## 何时用

想试试相近的操作，可以看 [`if`](if.md)。

## 快速上手

这个命令可能导致 ABC 退出，请先保存设计并避免在当前会话试跑。

## 工作原理

`-K` 控制 LUT 宽度，`-N` 控制要分析的最大割宽度。测试 `-K 4 -N 8` 时，`Abc_NodeLutMap` 在 `abcLut.c` 的层级检查中停止。需要普通 LUT 映射时可先用 `if -K 4`。

## 参数

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-K num` | 每个 LUT 的输入数 | 4 |
| `-N num` | 割大小上限 | 10 |
| `-h` | 显示命令用法 | — |
| `-v` | **仅帮助列出**。切换详细输出 | 是 |

## 易错点

候选会增加图中节点。以相同映射参数比较最终面积和深度，并检查中间步骤是否保留选择。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L102) · [`Abc_CommandSuperChoiceLut`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L1337) · [后端与限制](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcLut.c#L214)

处理函数中出现的符号 · [`Abc_NtkSuperChoiceLut`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L1344) · [`Abc_NtkToLogic`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L1401)

[`dch`](dch.md) · [`&dch`](gia-dch.md) · [`if`](if.md) · [术语表](../glossary.md)
