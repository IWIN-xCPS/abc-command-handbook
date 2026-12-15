# `&dsdb`

[English](../../en/commands/gia-dsdb.md)

按目标 LUT 大小利用不相交支撑分解重排逻辑。只处理局部窗口时需在层级与时间窗口之间选一种。

![目标 LUT 大小 → 按不相交支撑分解 → 面向 LUT 重新平衡逻辑](../figures/gia-dsdb.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&dsdb -K 4
&ps
```

输出示例

```text
pilot    : i/o =     10/      3  and =      20  lev =    4 (   4.00)  mem = 0.00 MB
```

## 工作原理

`-K 4` 设定分解时考虑的 LUT 容量。例中 `and = 20`、`lev = 4` 仍是 AIG 读数，实际 LUT 个数要等映射后才能看到。

不相交支持分解尝试把函数拆成依赖互不重叠的输入集合的子函数。不能继续拆分的部分可能保留为整体。

## 参数

```text
&dsdb [-LWKCR num] [-vh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-L num` | 优化层级高于此值的路径 | 0 |
| `-W num` | 优化落入指定窗口的路径 | 0 |
| `-K num` | LUT 输入数（LUT 大小） | 6 |
| `-C num` | 每个节点的割数 | 8 |
| `-R num` | 延迟放宽比例（num ≥ 0） | 0 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

先核对支持集和变量顺序。不同结构表示仍可能实现同一函数。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L162) · [`Abc_CommandAbc9Dsdb`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L4454)

处理函数中出现的符号 · [`If_DsdManVarNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L4542) · [`Gia_ManPerformDsdBalanceWin`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L4548) · [`Gia_ManPerformDsdBalance`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L4550)

[`print_dsd`](print_dsd.md) · [`read_truth`](read_truth.md) · [`strash`](strash.md) · [`read`](read.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
