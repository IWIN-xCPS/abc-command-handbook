# `undo`

[English](../../en/commands/undo.md)

恢复上一个已保存网络。用统计信息核对回退的版本，原来写出的文件仍然存在。

![当前设计 → 回退一个已存步骤 → 已写出的文件仍然保留](../figures/undo.svg)

## 何时用

示例准备步骤 · [`set`](set.md) → [`read`](read.md) → [`strash`](strash.md) → [`balance`](balance.md)

别名与简写 · `u`

## 快速上手

```abc
set backup
read examples/pilot.blif
strash
balance
undo
print_stats
```

输出示例

```text
pilot                         : i/o =   10/    3  lat =    0  and =     20  lev =  7
```

## 工作原理

回退按保存网络的先后顺序工作。一次统计打印通常不会产生新的网络版本。

普通网络保存在会话中。改变网络的命令可以留下带编号的旧版本，保留范围取决于备份设置。

## 参数

```text
undo
```

没有单独列出的短选项。

## 易错点

撤销前先写出关键版本。文件写入以及独立 GIA 工作区的变化不能靠普通网络备份恢复。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L108) · [`CmdCommandUndo`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L1047)

[`print_stats`](print_stats.md) · [`recall`](recall.md) · [`set`](set.md) · [`read`](read.md) · [`strash`](strash.md) · [`balance`](balance.md) · [术语表](../glossary.md)
