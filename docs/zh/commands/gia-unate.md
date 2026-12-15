# `&unate`

[English](../../en/commands/gia-unate.md)

分析组合输出相对于各输入的单调性。正单调表示将该输入从 0 变为 1 不会使输出下降。

![一个输入从 0 变到 1 → 固定其余输入 → 检查输出能否下降 · 固定 y，再把 x 从 0 提到 1。无论 y 取何值，与门输出都不会下降，因此对 x 正单调。](../figures/gia-unate.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/lab/and2.blif
strash
&get
&unate
```

输出示例

```text
Ins/Outs =    2/   1.  Total supp =     2.  Total unate =     2.
Total time =     0.00 sec
```

## 工作原理

示例两输入与的 `Total supp` 和 `Total unate` 均为 2，两个输入都只会令输出保持或升高。

沿扇入遍历可以得到结构支持集。若某个输入的两种取值在所有其余赋值下都给出相同结果，函数就不依赖它。

## 参数

```text
&unate [-avh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-a` | 切换对全部配对使用高效计算 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

重整逻辑可能改变可达节点。检查输入次序，再解读支持集中的编号。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L132) · [`Abc_CommandAbc9Unate`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L2904)

处理函数中出现的符号 · [`Gia_ManCheckUnateTest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L2906)

[`print_supp`](print_supp.md) · [`print_io`](print_io.md) · [`cec`](cec.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
