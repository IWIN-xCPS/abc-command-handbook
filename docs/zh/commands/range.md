# `range`

[English](../../en/commands/range.md)

将 AIG 能产生的输出组合编码为一个节点，便于判断哪些输出模式可以同时出现。

![AIG 输入赋值 → 收集可实现的输出组合 → 用一个节点编码值域](../figures/range.svg)

## 何时用

本例在普通工作区的与反相图（AIG）上操作。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md)

## 快速上手

```abc
read examples/pilot.blif
strash
range
print_stats
```

输出示例

```text
range                         : i/o =    3/    1  lat =    0  nd =     1  edge =      3  cube =  1024  lev = 1
```

## 工作原理

新节点有三个输入，对应原网络的三个输出。`cube = 1024` 不能解读为有 1024 种不同输出，三位最多只有八种组合。

普通逻辑网络的节点可以有多个扇入，并以局部布尔函数描述。换成 SOP 后，每个乘积项对应一个立方体。

## 参数

```text
range [-h]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-h` | 显示命令用法 | — |

## 易错点

先检查节点函数表示。转成 SOP 时，少量输入也可能展开成大量乘积项。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L129) · [`Abc_CommandRange`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L1752)

处理函数中出现的符号 · [`Abc_NtkCreateFromRange`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L1778)

[`sop`](sop.md) · [`strash`](strash.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [术语表](../glossary.md)
