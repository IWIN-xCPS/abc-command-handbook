# `&dc3old`

[English](../../en/commands/gia-dc3old.md)

在平衡步骤之间依次用六输入和四输入的 `&jf` 处理逻辑。展开别名可逐轮观察变化。

![平衡 GIA → 穿插 K 为 6 和 4 的 &jf → 检查与节点数和深度](../figures/gia-dc3old.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

在手册根目录启动 ABC。先输入 `source abc.rc` 加载脚本，再用 `alias &dc3old` 查看它依次执行哪些命令。

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&dc3old
&ps
```

输出示例

```text
pilot    : i/o =     10/      3  and =      20  lev =    5 (   4.00)  mem = 0.00 MB
```

## 工作原理

示例中 `and` 仍为 20，`lev` 却从 7 降到 5。重新组合长链可以减少串行依赖，即使门数没变。

```text
&b
&jf -K 6
&b
&jf -K 4
&b
```

## 参数

这是 `abc.rc` 中的命令序列。要改参数，展开后修改对应步骤，再逐条执行。

## 易错点

执行前检查别名展开、文件路径和覆盖行为。排错时分步执行并记录统计。

## 源码与延伸阅读

[脚本定义](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/abc.rc#L127)

[`&b`](gia-b.md) · [`&jf`](gia-jf.md) · [`alias`](alias.md) · [`source`](source.md) · [`resyn2`](resyn2.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
