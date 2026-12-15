# `topand`

[English](../../en/commands/topand.md)

沿单输出组合 miter 顶端的与结构拆分目标。要求输出直接由未取反的与节点驱动。

![同相的与根节点 → 暴露两个扇入 → 形成两个独立输出 · 要满足原目标，同一组赋值必须让两个输出同时为 1。分别求解可能得到不相容的输入。](../figures/topand.svg)

## 何时用

本例在普通工作区的与反相图（AIG）上操作。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md)

## 快速上手

```abc
read examples/lab/and2.blif
strash
topand
print_stats
```

输出示例

```text
and2                          : i/o =    2/    2  lat =    0  and =      0  lev =  0
```

## 工作原理

对 `a ∧ b` 拆分后得到两个直接输出 `a` 和 `b`，因而 `and = 0`。要使原目标为真，两个新输出必须在同一输入赋值下同时为真。

典型的组合 miter 对应比较两侧输出，再把差异汇总为一个信号。任何使它为真的赋值都会区分两侧。

## 参数

```text
topand [-h]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-h` | 显示命令用法 | — |

## 易错点

核对名称和位置配对。单向蕴含只排除一个方向的差异，双向等价需要更强的条件。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L133) · [`Abc_CommandTopAnd`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L2040)

处理函数中出现的符号 · [`Abc_NtkTopAnd`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L2044) · [`Abc_ObjFaninC0`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L2082) · [`Abc_NtkPo`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L2082) · [`Abc_ObjIsNode`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L2087) · [`Abc_ObjChild0`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L2087)

[`miter`](miter.md) · [`cec`](cec.md) · [`sat`](sat.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
