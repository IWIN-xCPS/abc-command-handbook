# `&compress2rs`

[English](../../en/commands/gia-compress2rs.md)

把 GIA 送入普通工作区，执行放宽层级限制并穿插重代入的压缩脚本，再取回结果。

![&put 送到普通网络 → compress2rs 放宽层级约束 → &get 取回 GIA](../figures/gia-compress2rs.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

在手册根目录启动 ABC。先输入 `source abc.rc` 加载脚本，再用 `alias &compress2rs` 查看它依次执行哪些命令。

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&compress2rs
&ps
```

输出示例

```text
pilot    : i/o =     10/      3  and =      19  lev =    5 (   4.00)  mem = 0.00 MB
```

## 工作原理

示例从 20 个 AND、7 层变为 19 个 AND、5 层。若想观察逐轮变化，可在普通工作区展开 `compress2rs` 并插入统计。

```text
&put
compress2rs
&get
```

## 参数

这是 `abc.rc` 中的命令序列。要改参数，展开后修改对应步骤，再逐条执行。

## 易错点

执行前检查别名展开、文件路径和覆盖行为。排错时分步执行并记录统计。

## 源码与延伸阅读

[脚本定义](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/abc.rc#L139)

[`&put`](gia-put.md) · [`compress2rs`](compress2rs.md) · [`&get`](gia-get.md) · [`alias`](alias.md) · [`source`](source.md) · [`resyn2`](resyn2.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
