# `rd_inv`

[English](../../en/commands/rd_inv.md)

利用自对偶和反自对偶函数的极性关系调整 AIG 中的反相分布。运行后可复核组合等价性。

![自对偶函数 f → 同时反转所有输入 → f(¬x) = ¬f(x)](../figures/rd_inv.svg)

## 何时用

本例在普通工作区的与反相图（AIG）上操作。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md)

## 快速上手

```abc
read examples/pilot.blif
strash
rd_inv
print_stats
```

输出示例

```text
The number of nodes on the critical paths =      7  (35.00 %)
Total 2 self-anti-dual functions, Critical(0.000000), Non-critical(1.000000) / 1 self-dual are modified, Critical(0.000000), Non-critical(1.000000). Total process rate 0.100000
pilot                         : i/o =   10/    3  lat =    0  and =     20  lev =  7
```

## 工作原理

自对偶函数满足 `f(¬x) = ¬f(x)`，其中 `¬x` 表示所有输入一起反相。这让设计者可以把输出处的反相移到各个输入端。

AIG 用二输入与节点和边上的反相位表示逻辑。两个局部实现共享子图时，替换一个锥能删掉的节点可能很少。

## 参数

```text
rd_inv
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-v` | 详细输出 | — |
| `-h` | 显示命令用法 | — |

## 易错点

保留原始网络，比较 `and` 和 `lev`。组合优化结束后还要检查等价性。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L111) · [`Abc_CommandRmInverter`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L494)

处理函数中出现的符号 · [`Abc_NtkRmInverter`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L523)

[`strash`](strash.md) · [`rewrite`](rewrite.md) · [`balance`](balance.md) · [`cec`](cec.md) · [`read`](read.md) · [术语表](../glossary.md)
