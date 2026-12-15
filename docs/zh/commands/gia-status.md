# `&status`

[English](../../en/commands/gia-status.md)

报告当前 GIA 差异电路的输出状态。核对未决输出，再选择适合的证明引擎。

![当前比较电路 → 查看各输出状态 → 定位未决目标](../figures/gia-status.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/lab/and2.blif
strash
&get
&status
```

输出示例

```text
Outputs =       1.  Unsat =       0.  Sat =       0.  Undec =       1.
```

## 工作原理

本例 `Undec = 1`，说明仍有一个未决输出。继续用合适的求解器处理它。

典型的组合 miter 对应比较两侧输出，再把差异汇总为一个信号。任何使它为真的赋值都会区分两侧。

## 参数

```text
&status [-h]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-h` | 显示命令用法 | — |

## 易错点

核对名称和位置配对。单向蕴含只排除一个方向的差异，双向等价需要更强的条件。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L129) · [`Abc_CommandAbc9Status`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L2691)

处理函数中出现的符号 · [`Gia_ManPrintMiterStatus`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L2710)

[`miter`](miter.md) · [`cec`](cec.md) · [`sat`](sat.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
