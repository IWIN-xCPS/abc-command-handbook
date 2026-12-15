# `print_auto`

[English](../../en/commands/print_auto.md)

查找使输出函数保持不变的输入异或平移。可用两输入异或函数观察同时翻转两个输入的效果。

![f = a ⊕ b → 同时翻转两个输入 → ¬a ⊕ ¬b = f](../figures/print_auto.svg)

## 何时用

示例准备步骤 · [`read_truth`](read_truth.md) → [`strash`](strash.md)

## 快速上手

```abc
read_truth 6
strash
print_auto
```

输出示例

```text
Output #  0: Inputs =  2. AutoK =  1.
The cumulative statistics for all outputs:
Ins=  2 InMax=  2   Outs=  1 Auto=  1   SumK=  1 KMax= 1 Supp=  2   Time=0.00
```

## 工作原理

若异或掩码为 m，检验的是任意 x 是否都有 `f(x) = f(x XOR m)`。全零掩码总成立。

沿扇入遍历可以得到结构支持集。若某个输入的两种取值在所有其余赋值下都给出相同结果，函数就不依赖它。

## 参数

```text
print_auto [-O <num>] [-nvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-O <num>` | 可选输出编号，从 0 开始 | all |
| `-n` | 启用直接的 BDD 计算 | 否 |
| `-v` | 启用详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

重整逻辑可能改变可达节点。检查输入次序，再解读支持集中的编号。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L111) · [`Abc_CommandPrintAuto`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L1147)

处理函数中出现的符号 · [`Abc_NtkAutoPrint`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L1154)

[`print_supp`](print_supp.md) · [`print_io`](print_io.md) · [`cec`](cec.md) · [`read_truth`](read_truth.md) · [`strash`](strash.md) · [术语表](../glossary.md)
