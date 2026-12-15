# `addinit`

[English](../../en/commands/addinit.md)

读入同名的 `.init` 初始化文件，处理无关初值、结构哈希并统一为零初始状态。示例需同时准备 `controller.blif` 与 `controller.init`。

![同名 .init 文件 → 处理未知初值 → 哈希并归一化为零初态](../figures/addinit.svg)

## 何时用

示例准备步骤 · [`read`](read.md)

在手册根目录启动 ABC。先输入 `source abc.rc` 加载脚本，再用 `alias addinit` 查看它依次执行哪些命令。

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
read controller.blif
addinit
```

## 工作原理

归一化时，初值为 1 的寄存器可以改存原状态的反相，两端配合取反。这样内部初值为 0，外部逻辑仍看到原来的初始值。

```text
read_init
undc
strash
zero
```

## 参数

这是 `abc.rc` 中的命令序列。要改参数，展开后修改对应步骤，再逐条执行。

## 易错点

执行前检查别名展开、文件路径和覆盖行为。排错时分步执行并记录统计。

## 源码与延伸阅读

[脚本定义](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/abc.rc#L121)

[`read_init`](read_init.md) · [`undc`](undc.md) · [`strash`](strash.md) · [`zero`](zero.md) · [`alias`](alias.md) · [`source`](source.md) · [`resyn2`](resyn2.md) · [`read`](read.md) · [术语表](../glossary.md)
