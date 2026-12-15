# `&dc4`

[English](../../en/commands/gia-dc4.md)

交替执行平衡、七输入和五输入的 `&jf` 及公因子提取，检查跨轮次出现的逻辑共享。

![平衡并运行 &jf → 提取公因子 → 对比共享度与层数](../figures/gia-dc4.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

在手册根目录启动 ABC。先输入 `source abc.rc` 加载脚本，再用 `alias &dc4` 查看它依次执行哪些命令。

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&dc4
&ps
```

输出示例

```text
pilot    : i/o =     10/      3  and =      21  lev =    4 (   3.67)  mem = 0.00 MB
```

## 工作原理

试例中 `lev` 从 7 降至 4，`and` 从 20 增至 21。若面积也重要，可与相同起点的 `&dc3` 对照，它用 19 个 AND 达到 4 层。

```text
&b
&jf -K 7
&fx
&b
&jf -K 5
&fx
&b
```

## 参数

这是 `abc.rc` 中的命令序列。要改参数，展开后修改对应步骤，再逐条执行。

## 易错点

执行前检查别名展开、文件路径和覆盖行为。排错时分步执行并记录统计。

## 源码与延伸阅读

[脚本定义](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/abc.rc#L128)

[`&b`](gia-b.md) · [`&jf`](gia-jf.md) · [`&fx`](gia-fx.md) · [`alias`](alias.md) · [`source`](source.md) · [`resyn2`](resyn2.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
