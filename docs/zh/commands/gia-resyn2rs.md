# `&resyn2rs`

[English](../../en/commands/gia-resyn2rs.md)

将 GIA 传到普通工作区，运行穿插八次重代入的 `resyn2rs`，再取回优化图。

![&put 从 GIA 传出 → resyn2rs 穿插八轮重代入 → &get 取回优化图](../figures/gia-resyn2rs.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

在手册根目录启动 ABC。先输入 `source abc.rc` 加载脚本，再用 `alias &resyn2rs` 查看它依次执行哪些命令。

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&resyn2rs
&ps
```

输出示例

```text
pilot    : i/o =     10/      3  and =      19  lev =    4 (   3.67)  mem = 0.00 MB
```

## 工作原理

示例结束时 `&ps` 给出 19 个 AND、4 层。若原先在普通工作区另存了一份待比较的网络，应先写入文件，因为起始的 `&put` 会替换它。

```text
&put
resyn2rs
&get
```

## 参数

这是 `abc.rc` 中的命令序列。要改参数，展开后修改对应步骤，再逐条执行。

## 易错点

执行前检查别名展开、文件路径和覆盖行为。排错时分步执行并记录统计。

## 源码与延伸阅读

[脚本定义](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/abc.rc#L138)

[`&put`](gia-put.md) · [`resyn2rs`](resyn2rs.md) · [`&get`](gia-get.md) · [`alias`](alias.md) · [`source`](source.md) · [`resyn2`](resyn2.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
