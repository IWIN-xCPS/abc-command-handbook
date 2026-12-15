# `recall`

[English](../../en/commands/recall.md)

根据已保存的步骤编号取回旧网络。若目标版本已超出备份范围，需要从输入重新执行。

![已保存的步骤编号 → 查询网络历史 → 恢复对应的网络快照](../figures/recall.svg)

## 何时用

示例准备步骤 · [`set`](set.md) → [`set`](set.md) → [`read`](read.md) → [`strash`](strash.md) → [`balance`](balance.md)

## 快速上手

```abc
set backup
set savesteps 4
read examples/pilot.blif
strash
balance
recall 3
print_stats
```

输出示例

```text
pilot                         : i/o =   10/    3  lat =    0  and =     20  lev =  7
```

## 工作原理

处理函数沿备份链寻找指定步骤并复制命中的网络。这里取回的图有 20 个与节点。

普通网络保存在会话中。改变网络的命令可以留下带编号的旧版本，保留范围取决于备份设置。

## 参数

```text
recall -h <num>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-h` | 显示命令用法 | — |

## 易错点

撤销前先写出关键版本。文件写入以及独立 GIA 工作区的变化不能靠普通网络备份恢复。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L109) · [`CmdCommandRecall`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L1081)

处理函数中出现的符号 · [`Cmd_FlagReadByName`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L1108) · [`Abc_NtkBackup`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L1120) · [`Abc_NtkDup`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L1124) · [`Abc_NtkStep`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L1155)

[`print_stats`](print_stats.md) · [`undo`](undo.md) · [`set`](set.md) · [`read`](read.md) · [`strash`](strash.md) · [`balance`](balance.md) · [术语表](../glossary.md)
