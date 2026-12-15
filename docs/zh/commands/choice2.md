# `choice2`

[English](../../en/commands/choice2.md)

在初始图、平衡后和连续多轮重综合后分别保存快照，让映射器比较更多等价结构。

![记录初始与平衡后的图 → 追加重综合快照 → 合并五份快照 · 多保存一次平衡结果和一次 resyn2 结果，共得五份快照。映射器可以在局部等价结构间选择。](../figures/choice2.svg)

## 何时用

本例在普通工作区的与反相图（AIG）上操作。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md)

在手册根目录启动 ABC。先输入 `source abc.rc` 加载脚本，再用 `alias choice2` 查看它依次执行哪些命令。

## 快速上手

```abc
read examples/pilot.blif
strash
choice2
print_stats
```

输出示例

```text
Fraiging part    1  (out of    1)  PI =    10. PO =     3. And =     36. Lev =    4.                                                                                          pilot      …
```

## 工作原理

这个脚本保存五份快照。本例和只保存三份的 `choice` 最后同为 32 个 AND、5 个选择，更多快照未必带来更多不同结构。

```text
fraig_store
balance
fraig_store
resyn
fraig_store
resyn2
fraig_store
resyn2
fraig_store
fraig_restore
```

## 参数

这是 `abc.rc` 中的命令序列。要改参数，展开后修改对应步骤，再逐条执行。

## 易错点

执行前检查别名展开、文件路径和覆盖行为。排错时分步执行并记录统计。

## 源码与延伸阅读

[脚本定义](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/abc.rc#L117)

[`fraig_store`](fraig_store.md) · [`balance`](balance.md) · [`resyn`](resyn.md) · [`resyn2`](resyn2.md) · [`fraig_restore`](fraig_restore.md) · [`alias`](alias.md) · [`source`](source.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
