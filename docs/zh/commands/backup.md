# `backup`

[English](../../en/commands/backup.md)

复制当前网络到单独的备份槽，便于实验后用 `restore` 取回。再次备份会覆盖前一份。

![保存原始 pilot → 平衡工作网络 → 恢复保存的图 · 平衡前后都有 20 个与节点。深度从 4 回到 7，说明 restore 恢复了原有结构。](../figures/backup.svg)

## 何时用

本例在普通工作区的与反相图（AIG）上操作。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md)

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

本例在平衡后取回备份，最终 `lev = 7`。只看与节点数会遗漏恢复效果，因为平衡前后都是 20 个。

普通网络保存在会话中。改变网络的命令可以留下带编号的旧版本，保留范围取决于备份设置。

## 参数

```text
backup [-h]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-h` | 显示命令用法 | — |

## 易错点

撤销前先写出关键版本。文件写入以及独立 GIA 工作区的变化不能靠普通网络备份恢复。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L78) · [`Abc_CommandBackup`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L246)

处理函数中出现的符号 · [`Abc_NtkDup`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L270)

[`print_stats`](print_stats.md) · [`undo`](undo.md) · [`recall`](recall.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
