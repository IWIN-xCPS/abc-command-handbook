# `saucy3`

[English](../../en/commands/saucy3.md)

分析布尔函数的对称性，寻找交换后仍保持功能的输入。可指定单一输出缩小分析范围。

![函数 f = a∧b → 交换 a 和 b → b∧a = f · 交换 a 和 b 不改变与函数真值表的任何一行，因此该置换是函数的一种对称性。](../figures/saucy3.svg)

## 何时用

本例在普通工作区的与反相图（AIG）上操作。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md)

## 快速上手

```abc
read examples/lab/and2.blif
strash
saucy3
```

生成文件 · `hadi.txt`

输出示例

```text
Build functional dependency graph (dependency stats are below) ... Total func supps   =        2.
Total struct supps =        2.
Sat runs SAT       =        0.
…
bad nodes = 0
Runtime =     0.00 sec
```

## 工作原理

示例报告 `(a b)`，因为 `a ∧ b = b ∧ a`。连同恒等置换，对称群大小正好是 2。

组合等价验证把对应输出的差异组成一个查询。能使差异为真的输入就是反例。

## 参数

```text
saucy3 [-O <name>] [-F <file>] [-iosqvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-O <name>` | 可选，只计算指定名称输出的对称性 | — |
| `-F <file>` | 将对称群生成元写入文件 | stdout |
| `-i` | 仅置换输入，保持输出不变 | 否 |
| `-o` | 仅置换输出，保持输入不变 | 否 |
| `-s` | 仅搜索输入之间的交换 | 否 |
| `-q` | 静默模式，不打印对称群生成元 | 否 |
| `-v` | 详细模式，打印搜索树 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

核对端口对应关系。达到资源上限时只能保留未决结论。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L116) · [`Abc_CommandSaucy`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L1808)

处理函数中出现的符号 · [`Abc_NtkDup`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L1889) · [`Abc_NtkOrderObjsByName`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L1890) · [`Abc_ObjName`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L1897)

[`cec`](cec.md) · [`miter`](miter.md) · [`sat`](sat.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
