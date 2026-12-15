# `fix_aig`

[English](../../en/commands/fix_aig.md)

先把 AIG 转回逻辑网络，处理不确定初态后重新结构哈希并统一为零初态。

![AIG 转回逻辑网络 → 处理未知初值并重新哈希 → 归一化为零初态](../figures/fix_aig.svg)

## 何时用

本例在普通工作区的与反相图（AIG）上操作。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md)

在手册根目录启动 ABC。先输入 `source abc.rc` 加载脚本，再用 `alias fix_aig` 查看它依次执行哪些命令。

## 快速上手

```abc
read examples/flows/bug.blif
strash
fix_aig
print_stats
```

输出示例

```text
pipeline                      : i/o =    1/    1  lat =    2  and =      1  lev =  1
```

## 工作原理

与 `blif2aig` 相比，开头多了 `logic`，方便从已有 AIG 进入同一套初态处理流程。示例处理后仍保留两个寄存器。

```text
logic
undc
strash
zero
```

## 参数

这是 `abc.rc` 中的命令序列。要改参数，展开后修改对应步骤，再逐条执行。

## 易错点

执行前检查别名展开、文件路径和覆盖行为。排错时分步执行并记录统计。

## 源码与延伸阅读

[脚本定义](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/abc.rc#L142)

[`logic`](logic.md) · [`undc`](undc.md) · [`strash`](strash.md) · [`zero`](zero.md) · [`alias`](alias.md) · [`source`](source.md) · [`resyn2`](resyn2.md) · [`read`](read.md) · [术语表](../glossary.md)
