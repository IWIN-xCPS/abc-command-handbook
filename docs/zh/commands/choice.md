# `choice`

[English](../../en/commands/choice.md)

保存初始图、`resyn` 后的图和继续执行 `resyn2` 后的图，再合并等价结构供映射选择。

![保存初始 AIG → 依次保存两轮重综合结果 → 合并三份快照 · 三份快照可产生超过三个备选。pilot 的合并结果显示 choice = 5，统计对象是图中的节点。](../figures/choice.svg)

## 何时用

本例在普通工作区的与反相图（AIG）上操作。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md)

在手册根目录启动 ABC。先输入 `source abc.rc` 加载脚本，再用 `alias choice` 查看它依次执行哪些命令。

## 快速上手

```abc
read examples/pilot.blif
strash
choice
print_stats
```

输出示例

```text
Fraiging part    1  (out of    1)  PI =    10. PO =     3. And =     36. Lev =    4.                                                                                          pilot      …
```

## 工作原理

脚本存入三份快照，示例合并后却显示 `choice = 5`。此字段统计图内保留的结构选择，和存入的整图份数是两个概念。

```text
fraig_store
resyn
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

[脚本定义](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/abc.rc#L116)

[`fraig_store`](fraig_store.md) · [`resyn`](resyn.md) · [`resyn2`](resyn2.md) · [`fraig_restore`](fraig_restore.md) · [`alias`](alias.md) · [`source`](source.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
