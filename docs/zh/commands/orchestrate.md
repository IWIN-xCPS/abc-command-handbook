# `orchestrate`

[English](../../en/commands/orchestrate.md)

在同一 AIG 的局部候选上协调重写、因式分解和重代入，比较不同变换能带来的收益。

![同一片 AIG 区域 → 比较三种变换 → 按局部收益选择](../figures/orchestrate.svg)

## 何时用

本例在普通工作区的与反相图（AIG）上操作。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md)

## 快速上手

```abc
read examples/pilot.blif
strash
orchestrate
print_stats
```

输出示例

```text
pilot                         : i/o =   10/    3  lat =    0  and =     20  lev =  6
```

## 工作原理

试例中 AND 数仍为 20，深度从 7 降至 6。局部改写会改变后面节点可以复用的子图，单独运行各变换的收益不能直接相加。

AIG 用二输入与节点和边上的反相位表示逻辑。两个局部实现共享子图时，替换一个锥能删掉的节点可能很少。

## 参数

```text
orchestrate [-KNFZzlvwh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-K <num>` | 重代入的割大小上限，取 4 到 16 | 8 |
| `-N <num>` | 重代入最多增加的节点数，取 0 到 3 | 1 |
| `-F <num>` | 重代入计算可观测无关条件时的扇出层数 | 0 |
| `-Z` | 切换重构允许零收益替换 | 是 |
| `-z` | 切换重写允许零收益替换 | 是 |
| `-l` | 切换在重代入、重写和重构时保持层数 | 是 |
| `-v` | 切换重代入、重写和重构的详细输出 | 否 |
| `-w` | 切换重代入、重写和重构的更细粒度输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

保留原始网络，比较 `and` 和 `lev`。组合优化结束后还要检查等价性。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L113) · [`Abc_CommandOrchestrate`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L545)

处理函数中出现的符号 · [`Rwr_Precompute`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L568) · [`Abc_NtkOrchLocal`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L571) · [`Abc_NtkOchestration`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L573) · [`Abc_NtkGetChoiceNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L667) · [`Abc_NtkDup`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L685)

[`strash`](strash.md) · [`rewrite`](rewrite.md) · [`balance`](balance.md) · [`cec`](cec.md) · [`read`](read.md) · [术语表](../glossary.md)
