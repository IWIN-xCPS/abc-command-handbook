# `dfraig`

[English](../../en/commands/dfraig.md)

在普通 AIG 上使用 DAR 做功能归约。可保留等价实现，或单独启用更激进的推测模式。

![AIG 节点 → DAR 功能归约 → -c 保留等价备选结构 · 加上 -c 后，已经证明等价的实现还可作为映射时的候选。](../figures/dfraig.svg)

## 何时用

本例在普通工作区的与反相图（AIG）上操作。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md)

## 快速上手

```abc
read examples/pilot.blif
strash
dfraig
print_stats
```

输出示例

```text
pilot                         : i/o =   10/    3  lat =    0  and =     20  lev =  7
```

## 工作原理

`-c` 保留可供映射的等价实现，`-r` 会采用推测归约。启用后者时，应用独立等价检查确认归约结果再继续综合。

AIG 用二输入与节点和边上的反相位表示逻辑。两个局部实现共享子图时，替换一个锥能删掉的节点可能很少。

## 参数

```text
dfraig [-C num] [-sprcvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-C num` | 冲突次数上限 | 100 |
| `-s` | 切换是否考虑稀疏函数 | 是 |
| `-p` | 切换是否尝试证明比较电路的输出 | 否 |
| `-r` | 切换是否执行推测性归约 | 否 |
| `-c` | 切换是否累积结构选择 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

保留原始网络，比较 `and` 和 `lev`。组合优化结束后还要检查等价性。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L103) · [`Abc_CommandDFraig`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L623)

处理函数中出现的符号 · [`Abc_NtkDarFraig`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L628)

[`strash`](strash.md) · [`rewrite`](rewrite.md) · [`balance`](balance.md) · [`cec`](cec.md) · [`read`](read.md) · [术语表](../glossary.md)
