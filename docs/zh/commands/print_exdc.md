# `print_exdc`

[English](../../en/commands/print_exdc.md)

查看附着在当前网络上的外部无关条件及其规模，帮助界定等价检查中忽略的输入情形。

![原电路 a ∧ b → 外部掩码 a ∨ b → 报告掩码网络 · 报告的两个乘积项描述的是或函数掩码，原电路中的与函数只有一个乘积项。](../figures/print_exdc.svg)

## 何时用

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`exdc_set`](exdc_set.md)

别名与简写 · `pex = print_exdc -d`

## 快速上手

```abc
read examples/lab/and2.blif
strash
exdc_set examples/flows/or.blif
print_exdc
```

输出示例

```text
EXDC network statistics:
gate                          : i/o =    2/    1  lat =    0  nd =     1  edge =      2  cube =     2  lev = 1
```

## 工作原理

外部无关条件标记不必约束输出的输入组合。核对这些条件是否对应当前环境假设。先用 `exdc_set` 挂接一张独立的 OR 网络。请核对输出标题 `EXDC network statistics`，下方的数字描述这张辅助网络。

普通逻辑网络的节点可以有多个扇入，并以局部布尔函数描述。换成 SOP 后，每个乘积项对应一个立方体。

## 参数

```text
print_exdc [-dh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-s` | 源码 · 切换简短输出 | — |
| `-d` | 切换打印无关条件百分比 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

先检查节点函数表示。转成 SOP 时，少量输入也可能展开成大量乘积项。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L94) · [`Abc_CommandPrintExdc`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L276)

处理函数中出现的符号 · [`Abc_NtkSpacePercentage`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L283) · [`Abc_NtkStrash`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L322) · [`Abc_ObjChild0`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L323) · [`Abc_NtkPo`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L323) · [`Abc_NtkPrintStats`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L341)

[`sop`](sop.md) · [`strash`](strash.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`exdc_set`](exdc_set.md) · [术语表](../glossary.md)
