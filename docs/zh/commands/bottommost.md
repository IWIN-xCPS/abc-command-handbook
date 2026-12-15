# `bottommost`

[English](../../en/commands/bottommost.md)

保留组合 AIG 靠近输入的若干层，便于单独研究底层逻辑。结果会替换当前网络。

![从输入端出发 → 保留前两层 → pilot 的输入侧切片 · 保留的逻辑仍有 10 个输入。4 个边界信号成为输出，因此切片的接口与原电路不同。](../figures/bottommost.svg)

## 何时用

本例在普通工作区的与反相图（AIG）上操作。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md)

## 快速上手

```abc
read examples/pilot.blif
strash
bottommost -N 2
print_stats
```

输出示例

```text
pilot                         : i/o =   10/    4  lat =    0  and =      7  lev =  2
```

## 工作原理

保留两层后，示例有 7 个与节点、4 个输出。输出表示截断边界上的信号，所以数量可以超过原来的 3 个。

AIG 用二输入与节点和边上的反相位表示逻辑。两个局部实现共享子图时，替换一个锥能删掉的节点可能很少。

## 参数

```text
bottommost [-N num] [-h]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-N num` | 逻辑层数上限 | 10 |
| `-h` | 显示命令用法 | — |

## 易错点

保留原始网络，比较 `and` 和 `lev`。组合优化结束后还要检查等价性。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L132) · [`Abc_CommandBottommost`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L1960)

处理函数中出现的符号 · [`Abc_NtkBottommost`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L1964)

[`strash`](strash.md) · [`rewrite`](rewrite.md) · [`balance`](balance.md) · [`cec`](cec.md) · [`read`](read.md) · [术语表](../glossary.md)
