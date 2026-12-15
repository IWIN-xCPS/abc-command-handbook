# `append`

[English](../../en/commands/append.md)

在当前 AIG 中接入另一份组合逻辑，按名复用已有输入并追加输出，便于同时观察两组函数。

![pilot 原有三个输出 → 复用 a、b 和它们的与门 → 增加一个可观察输出 · 追加电路计算 a ∧ b，当前图中已有这个节点，因此只有输出数量增加。](../figures/append.svg)

## 何时用

本例在普通工作区的与反相图（AIG）上操作。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md)

## 快速上手

```abc
read examples/pilot.blif
strash
append examples/flows/and.blif
print_stats
```

输出示例

```text
Networks have different number of primary inputs.
Abc_NtkAppend(): The union of the network PIs is computed (warning).
pilot                         : i/o =   10/    4  lat =    0  and =     20  lev =  7
```

## 工作原理

示例提示计算输入并集。原图已有 `a,b` 和 `a ∧ b`，所以输出增至 4 个，而输入仍为 10 个、与节点仍为 20 个。

AIG 用二输入与节点和边上的反相位表示逻辑。两个局部实现共享子图时，替换一个锥能删掉的节点可能很少。

## 参数

```text
append [-h] <file>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-c` | **不生效**。不会改变组合逻辑处理方式。 | — |
| `-h` | 显示命令用法 | — |

## 易错点

保留原始网络，比较 `and` 和 `lev`。组合优化结束后还要检查等价性。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L121) · [`Abc_CommandAppend`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L951)

处理函数中出现的符号 · [`Io_Read`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L988) · [`Abc_NtkAppend`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L1001) · [`Abc_AigCleanup`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L1009)

[`strash`](strash.md) · [`rewrite`](rewrite.md) · [`balance`](balance.md) · [`cec`](cec.md) · [`read`](read.md) · [术语表](../glossary.md)
