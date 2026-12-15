# `print_symm`

[English](../../en/commands/print_symm.md)

寻找交换后不改变输出函数的输入变量，适合核对对称运算和可互换引脚。

![f(a,b) = a ∧ b → 交换 a 和 b → f(b,a) = f(a,b)](../figures/print_symm.svg)

## 何时用

示例准备步骤 · [`read_truth`](read_truth.md) → [`strash`](strash.md)

别名与简写 · `psy`

## 快速上手

```abc
read_truth 8
strash
print_symm
```

输出示例

```text
Total func supps   =        2.
Total struct supps =        2.
Sat runs SAT       =        0.
…
TOTAL        =     0.00 sec
The total number of symmetries is 1.
```

## 工作原理

把两个输入对调，若所有赋值下输出仍相同，就可把这对变量视为对称。与函数的两个输入就是一例。

沿扇入遍历可以得到结构支持集。若某个输入的两种取值在所有其余赋值下都给出相同结果，函数就不依赖它。

## 参数

```text
print_symm [-bnrvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-b` | 在 BDD 和 SAT 计算方法之间切换 | SAT |
| `-n` | 启用直接的 BDD 计算 | 否 |
| `-r` | 启用 BDD 变量动态重排 | 是 |
| `-v` | 启用详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

重整逻辑可能改变可达节点。检查输入次序，再解读支持集中的编号。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L109) · [`Abc_CommandPrintSymms`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L1000)

处理函数中出现的符号 · [`Abc_NtkSymmetries`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L1008) · [`Abc_NtkStrash`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L1052)

[`print_supp`](print_supp.md) · [`print_io`](print_io.md) · [`cec`](cec.md) · [`read_truth`](read_truth.md) · [`strash`](strash.md) · [术语表](../glossary.md)
