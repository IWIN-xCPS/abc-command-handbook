# `resub_core`

[English](../../en/commands/resub_core.md)

对单个重代入实例进行多轮搜索。

![单输出 PLA → 多轮搜索重代入解 → 若找到解则替换当前网络](../figures/resub_core.svg)

## 何时用

默认保留输入文件，启用 `-s` 才把结果写回。

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
resub_core -I 2 -R 2 problem.pla
```

## 工作原理

后端要求单输出 PLA 格式的问题。成功时会用解生成网络并替换普通工作区的当前网络，即使没有开启 `-s` 也会发生这一步。

AIG 用二输入与节点和边上的反相位表示逻辑。两个局部实现共享子图时，替换一个锥能删掉的节点可能很少。

## 参数

```text
resub_core [-IR <num>] [-svh] <file>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-I num` | 迭代次数 | 1 |
| `-R num` | 每次迭代的轮数 | 1 |
| `-s` | 切换是否将结果写回输入文件 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

保留原始网络，比较 `and` 和 `lev`。组合优化结束后还要检查等价性。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L75) · [`Abc_CommandResubCore`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L930)

处理函数中出现的符号 · [`Supp_ManSolveOne`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L932) · [`Gia_ManToAig`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L985) · [`Abc_NtkFromAigPhase`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L986) · [`Aig_ManStop`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L988)

[`strash`](strash.md) · [`rewrite`](rewrite.md) · [`balance`](balance.md) · [`cec`](cec.md) · [术语表](../glossary.md)
