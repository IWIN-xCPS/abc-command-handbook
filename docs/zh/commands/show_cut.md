# `show_cut`

[English](../../en/commands/show_cut.md)

绘制指定节点周围的割，观察哪些边界信号足以决定根节点。

![指定根节点 → 定位割边界 → 查看决定根值的信号](../figures/show_cut.svg)

## 何时用

本例在普通工作区的与反相图（AIG）上操作。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md)

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
read examples/pilot.blif
strash
show_cut match
```

## 工作原理

从根到输入的每条路径都应经过割的叶节点。固定叶值就能确定根值。`strash` 后内部名称可能消失。示例选用保留的输出名 `match`，可先用 `print_io match` 核对驱动节点。

图形视图把网络对象与依赖关系投影成节点和边。适合从输出反向追踪小逻辑锥。

## 参数

```text
show_cut [-N <num>] [-C <num>] [-h] <node>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-N <num>` | 要计算的割的最大规模 | 10 |
| `-C <num>` | 包含该割的逻辑锥的支持集大小上限 | 1000000000 |
| `-h` | 显示命令用法 | — |

## 易错点

检查本地渲染器和图形环境。先缩小范围，避免把整张大图交给布局器。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L124) · [`Abc_CommandShowCut`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L2141)

处理函数中出现的符号 · [`Abc_NodeShowCut`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L2148) · [`Abc_NtkFindNode`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L2204)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
