# `qvar`

[English](../../en/commands/qvar.md)

对指定变量做布尔量化。存在量化将两个余因子取或，全称量化则取与。

![从 a ∧ b 开始 → 计算两个余因子 → 用或运算或与运算消去 a · 本例对 a 作存在量化。恰在 b 为 1 时可以找到满足条件的 a，因此结果直接连接到 b。](../figures/qvar.svg)

## 何时用

本例在普通工作区的与反相图（AIG）上操作。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md)

## 快速上手

```abc
read examples/lab/and2.blif
strash
qvar -I 0
print_stats
```

输出示例

```text
and2                          : i/o =    2/    1  lat =    0  and =      0  lev =  0
```

## 工作原理

对 `a ∧ b` 消去 `a` 时，两个余因子分别为 0 和 `b`，它们的或就是 `b`。因此结果无需与节点。

AIG 用二输入与节点和边上的反相位表示逻辑。两个局部实现共享子图时，替换一个锥能删掉的节点可能很少。

## 参数

```text
qvar [-I num] [-uvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-I num` | 待量化变量的编号，从零开始 | 0 |
| `-u` | 切换是否使用全称量化 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

保留原始网络，比较 `and` 和 `lev`。组合优化结束后还要检查等价性。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L144) · [`Abc_CommandQuaVar`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L3078)

处理函数中出现的符号 · [`Abc_NtkQuantify`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L3082) · [`Abc_NtkGetChoiceNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L3122) · [`Abc_NtkStrash`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L3129) · [`Abc_NtkCleanData`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L3132) · [`Abc_AigCleanup`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L3133)

[`strash`](strash.md) · [`rewrite`](rewrite.md) · [`balance`](balance.md) · [`cec`](cec.md) · [`read`](read.md) · [术语表](../glossary.md)
