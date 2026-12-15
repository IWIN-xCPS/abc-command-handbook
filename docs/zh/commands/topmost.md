# `topmost`

[English](../../en/commands/topmost.md)

只保留组合 AIG 最靠近输出的若干层，把截断边界作为新输入。

![从输出端出发 → 保留最后两层 → pilot 的输出侧切片 · 保留原来的三个输出。从已删除部分传来的信号成为切片的新输入。](../figures/topmost.svg)

## 何时用

本例在普通工作区的与反相图（AIG）上操作。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md)

## 快速上手

```abc
read examples/pilot.blif
strash
topmost -N 2
print_stats
```

输出示例

```text
pilot                         : i/o =    5/    3  lat =    0  and =      2  lev =  2
```

## 工作原理

示例截取两层后只保留五个输入。原电路中由共同逻辑决定的边界信号在截取后可独立赋值，因此局部反例需在原图上复核。

AIG 用二输入与节点和边上的反相位表示逻辑。两个局部实现共享子图时，替换一个锥能删掉的节点可能很少。

## 参数

```text
topmost [-N num] [-h]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-N num` | 逻辑层数上限 | 10 |
| `-h` | 显示命令用法 | — |

## 易错点

保留原始网络，比较 `and` 和 `lev`。组合优化结束后还要检查等价性。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L131) · [`Abc_CommandTopmost`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L1880)

处理函数中出现的符号 · [`Abc_NtkTopmost`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L1884)

[`strash`](strash.md) · [`rewrite`](rewrite.md) · [`balance`](balance.md) · [`cec`](cec.md) · [`read`](read.md) · [术语表](../glossary.md)
