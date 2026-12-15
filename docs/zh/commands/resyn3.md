# `resyn3`

[English](../../en/commands/resyn3.md)

在多轮平衡之间执行不同割大小的重代入，后半程用 `rsz` 放宽收益门槛。

![平衡与重代入交替 → 用 rsz 允许零收益 → 在 rsz -K 5 后再次平衡](../figures/resyn3.svg)

## 何时用

本例在普通工作区的与反相图（AIG）上操作。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md)

在手册根目录启动 ABC。先输入 `source abc.rc` 加载脚本，再用 `alias resyn3` 查看它依次执行哪些命令。

## 快速上手

```abc
read examples/pilot.blif
strash
resyn3
print_stats
```

输出示例

```text
pilot                         : i/o =   10/    3  lat =    0  and =     20  lev =  4
```

## 工作原理

最后一次 `rsz -K 5` 将割限制到五个叶子，接着还会再平衡一次。试例最终有 20 个 AND、4 层，不能把全部层级变化都归给重代入。

```text
b
rs
rs -K 6
b
rsz
rsz -K 6
b
rsz -K 5
b
```

## 参数

这是 `abc.rc` 中的命令序列。要改参数，展开后修改对应步骤，再逐条执行。

## 易错点

执行前检查别名展开、文件路径和覆盖行为。排错时分步执行并记录统计。

## 源码与延伸阅读

[脚本定义](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/abc.rc#L113)

[`balance`](balance.md) · [`resub`](resub.md) · [`alias`](alias.md) · [`source`](source.md) · [`resyn2`](resyn2.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
