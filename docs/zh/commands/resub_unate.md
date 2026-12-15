# `resub_unate`

[English](../../en/commands/resub_unate.md)

利用单调性求解一个重代入实例，可分别限制结果节点数和需要考虑的双极性除子数。

![可复用的输入信号 → 筛选双极性除子 → 搜索规模受限的解](../figures/resub_unate.svg)

## 何时用

重代入时如果能利用输入的单调性，可以尝试缩小搜索范围。

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
resub_unate -L 8 -D 20 problem.pla
```

## 工作原理

把问题中每个已有输入看作可复用信号。`-D 20` 限制搜索时考虑的双极性候选，`-L 8` 则限制解中能新建的节点数。

AIG 用二输入与节点和边上的反相位表示逻辑。两个局部实现共享子图时，替换一个锥能删掉的节点可能很少。

## 参数

```text
resub_unate [-LD <num>] [-svh] <file>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-L num` | 节点数上限 | 16 |
| `-D num` | 考虑的双极性因子数量上限 | 50 |
| `-s` | 切换是否将结果写回输入文件 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

保留原始网络，比较 `and` 和 `lev`。组合优化结束后还要检查等价性。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L74) · [`Abc_CommandResubUnate`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L842)

处理函数中出现的符号 · [`Gia_ManResubUnateOne`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L844) · [`Gia_ManToAig`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L897) · [`Abc_NtkFromAigPhase`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L898) · [`Aig_ManStop`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L900)

[`strash`](strash.md) · [`rewrite`](rewrite.md) · [`balance`](balance.md) · [`cec`](cec.md) · [术语表](../glossary.md)
