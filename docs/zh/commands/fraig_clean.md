# `fraig_clean`

[English](../../en/commands/fraig_clean.md)

清空专供 FRAIG 合并使用的内部网络快照。确认后续无需恢复这些候选再执行。

![已保存的 AIG 副本 → 清空 FRAIG 快照库 → 当前网络仍可用 · 快照与当前网络相互独立。清空快照不能撤销对当前网络的修改。](../figures/fraig_clean.svg)

## 何时用

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`fraig_store`](fraig_store.md)

## 快速上手

```abc
read examples/pilot.blif
strash
fraig_store
fraig_clean
```

## 工作原理

`fraig_store` 存的是独立副本。示例清空这些副本后，仍可对当前网络运行 `print_stats`，若要合并则需重新保存候选。

普通网络保存在会话中。改变网络的命令可以留下带编号的旧版本，保留范围取决于备份设置。

## 参数

```text
fraig_clean [-h]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-d` | 源码 · 切换复制选项 `fDuplicate` | — |
| `-h` | 显示命令用法 | — |

## 易错点

撤销前先写出关键版本。文件写入以及独立 GIA 工作区的变化不能靠普通网络备份恢复。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L109) · [`Abc_CommandFraigClean`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L1211)

处理函数中出现的符号 · [`Abc_NtkFraigStoreClean`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L1232)

[`print_stats`](print_stats.md) · [`undo`](undo.md) · [`recall`](recall.md) · [`read`](read.md) · [`strash`](strash.md) · [`fraig_store`](fraig_store.md) · [术语表](../glossary.md)
