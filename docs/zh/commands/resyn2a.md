# `resyn2a`

[English](../../en/commands/resyn2a.md)

用八轮平衡与重写优化 AIG，后半程允许零收益重写。适合与含因式分解的 `resyn2` 对照。

![四轮平衡 → 穿插四轮重写 → 后期重写允许零收益 · 第 5 和第 7 步的 rwz 允许替换后节点数不变。紧随其后的平衡操作可能利用新的分组缩短路径。](../figures/resyn2a.svg)

## 何时用

本例在普通工作区的与反相图（AIG）上操作。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md)

在手册根目录启动 ABC。先输入 `source abc.rc` 加载脚本，再用 `alias resyn2a` 查看它依次执行哪些命令。

## 快速上手

```abc
read examples/pilot.blif
strash
resyn2a
print_stats
```

输出示例

```text
pilot                         : i/o =   10/    3  lat =    0  and =     20  lev =  4
```

## 工作原理

四次平衡穿插在四次重写之间。示例的 20 个 AND 没有减少，层数从 7 降到 4，说明调整分组本身就能缩短最长路径。

```text
b
rw
b
rw
rwz
b
rwz
b
```

## 参数

这是 `abc.rc` 中的命令序列。要改参数，展开后修改对应步骤，再逐条执行。

## 易错点

执行前检查别名展开、文件路径和覆盖行为。排错时分步执行并记录统计。

## 源码与延伸阅读

[脚本定义](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/abc.rc#L112)

[`balance`](balance.md) · [`rewrite`](rewrite.md) · [`alias`](alias.md) · [`source`](source.md) · [`resyn2`](resyn2.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
