# `restore`

[English](../../en/commands/restore.md)

从 `backup` 槽取回网络副本，适合在同一初始设计上重复比较不同优化。

![backup 保存的网络 → 取回备份副本 → 恢复为当前网络](../figures/restore.svg)

## 何时用

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`backup`](backup.md) → [`balance`](balance.md)

## 快速上手

```abc
read examples/pilot.blif
strash
backup
balance
restore
print_stats
```

输出示例

```text
pilot                         : i/o =   10/    3  lat =    0  and =     20  lev =  7
```

## 工作原理

恢复时程序复制备份到当前网络，这使你能在同一份备份上反复尝试不同操作。

普通网络保存在会话中。改变网络的命令可以留下带编号的旧版本，保留范围取决于备份设置。

## 参数

```text
restore [-h]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-h` | 显示命令用法 | — |

## 易错点

撤销前先写出关键版本。文件写入以及独立 GIA 工作区的变化不能靠普通网络备份恢复。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L79) · [`Abc_CommandRestore`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L291)

处理函数中出现的符号 · [`Abc_NtkDup`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L312)

[`print_stats`](print_stats.md) · [`undo`](undo.md) · [`recall`](recall.md) · [`read`](read.md) · [`strash`](strash.md) · [`backup`](backup.md) · [`balance`](balance.md) · [术语表](../glossary.md)
