# `expand`

[English](../../en/commands/expand.md)

在不覆盖必须为零区域的前提下扩大单层 SOP 的输入立方。省略文件时使用当前函数的补集作为零集。

![与函数仅在 11 时为真 → 尝试去掉 b → 新增的 10 不合法 · 扩大后的立方 1– 会包含原本必须输出 0 的 10。去掉 a 则会误收 01，所以两个文字都要保留。](../figures/expand.svg)

## 何时用

示例准备步骤 · [`read`](read.md)

## 快速上手

```abc
read examples/flows/and.blif
expand
print_stats
```

输出示例

```text
Warning: Using the complement of the current network as its offset.
gate                          : i/o =    2/    1  lat =    0  nd =     1  edge =      2  cube =     1  lev = 1
```

## 工作原理

与门的 `11` 若放宽成 `1-`，就会覆盖必须为零的 `10`。另一位也不能删除，所以本例仍只有一个两文字乘积项。

普通逻辑网络的节点可以有多个扇入，并以局部布尔函数描述。换成 SOP 后，每个乘积项对应一个立方体。

## 参数

```text
expand [-vh] <file>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

先检查节点函数表示。转成 SOP 时，少量输入也可能展开成大量乘积项。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L138) · [`Abc_CommandExpand`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L2515)

处理函数中出现的符号 · [`Abc_NtkExpandCubes`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L2517) · [`Abc_NtkLevel`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L2544) · [`Abc_NtkDup`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L2553) · [`Io_Read`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L2558) · [`Abc_NtkStrash`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L2566)

[`sop`](sop.md) · [`strash`](strash.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [术语表](../glossary.md)
