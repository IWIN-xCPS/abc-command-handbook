# `print_unate`

[English](../../en/commands/print_unate.md)

检查输出对各输入的单调性。若同一输入在不同条件下能让输出上升或下降，它就不是单调变量。

![把 a 从 0 改成 1 → 每次固定 b 再比较 → 两个输入都正单调 · 增大 a 不会使输出降低。交换两个输入，同样可以证明 b 正单调。](../figures/print_unate.svg)

## 何时用

示例准备步骤 · [`read_truth`](read_truth.md) → [`strash`](strash.md)

别名与简写 · `pun`

## 快速上手

```abc
read_truth 8
strash
print_unate
```

输出示例

```text
Shared BDD size =      7 nodes.
Ins/Outs =    2/   1.  Total supp =     2.  Total unate =     2.
Glob BDDs =     0.01 sec
Unateness =     0.00 sec
Total     =     0.01 sec
```

## 工作原理

比较固定某一输入为 0 和 1 时的余因子。后者始终不小于前者时函数对此输入正单调。

沿扇入遍历可以得到结构支持集。若某个输入的两种取值在所有其余赋值下都给出相同结果，函数就不依赖它。

## 参数

```text
print_unate [-bnvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-b` | 在 BDD 和 SAT 计算方法之间切换 | BDD |
| `-n` | 切换直接基于 BDD 的计算 | 否 |
| `-v` | 启用详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

重整逻辑可能改变可达节点。检查输入次序，再解读支持集中的编号。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L110) · [`Abc_CommandPrintUnate`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L1080)

处理函数中出现的符号 · [`Abc_NtkPrintUnate`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L1087)

[`print_supp`](print_supp.md) · [`print_io`](print_io.md) · [`cec`](cec.md) · [`read_truth`](read_truth.md) · [`strash`](strash.md) · [术语表](../glossary.md)
