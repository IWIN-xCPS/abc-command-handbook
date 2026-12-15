# `andpos`

[English](../../en/commands/andpos.md)

将组合 AIG 的多个主输出合并为一个与信号。后续 SAT 查询要求所有原输出同时为真。

![输出 p 和 q → 要求两个目标同时成立 → p ∧ q](../figures/andpos.svg)

## 何时用

本例在普通工作区的与反相图（AIG）上操作。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md)

## 快速上手

```abc
read examples/pilot.blif
strash
andpos
print_stats
```

输出示例

```text
pilot                         : i/o =   10/    1  lat =    0  and =     22  lev =  9
```

## 工作原理

三个输出用两个二输入与门合并。示例中 `and` 从 20 增至 22，`lev` 从 7 增至 9。

典型的组合 miter 对应比较两侧输出，再把差异汇总为一个信号。任何使它为真的赋值都会区分两侧。

## 参数

```text
andpos [-h]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-c` | **不生效**。不会改变组合逻辑处理方式。 | — |
| `-h` | 显示命令用法 | — |

## 易错点

核对名称和位置配对。单向蕴含只排除一个方向的差异，双向等价需要更强的条件。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L115) · [`Abc_CommandAndPos`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L509)

处理函数中出现的符号 · [`Abc_NtkCombinePos`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L554)

[`miter`](miter.md) · [`cec`](cec.md) · [`sat`](sat.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
