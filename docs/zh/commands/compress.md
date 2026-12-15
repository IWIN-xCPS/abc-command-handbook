# `compress`

[English](../../en/commands/compress.md)

按 `resyn` 的六个步骤交替平衡和重写，每步都用 `-l` 放宽层级要求。

![平衡后重写 → 允许零收益重写，再平衡 → 重复最后两步 · 六步都带 -l。两次 rwz 即使没有立即减少与节点，也能改变共享关系。](../figures/compress.svg)

## 何时用

本例在普通工作区的与反相图（AIG）上操作。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md)

在手册根目录启动 ABC。先输入 `source abc.rc` 加载脚本，再用 `alias compress` 查看它依次执行哪些命令。

## 快速上手

```abc
read examples/pilot.blif
strash
compress
print_stats
```

输出示例

```text
pilot                         : i/o =   10/    3  lat =    0  and =     20  lev =  4
```

## 工作原理

两次 `rwz` 都允许节点数暂时不变的改写，这能给随后的平衡提供新的分组。示例最终仍有 20 个 AND，层数从 7 降到 4。

```text
b -l
rw -l
rwz -l
b -l
rwz -l
b -l
```

## 参数

这是 `abc.rc` 中的命令序列。要改参数，展开后修改对应步骤，再逐条执行。

## 易错点

执行前检查别名展开、文件路径和覆盖行为。排错时分步执行并记录统计。

## 源码与延伸阅读

[脚本定义](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/abc.rc#L114)

[`balance`](balance.md) · [`rewrite`](rewrite.md) · [`alias`](alias.md) · [`source`](source.md) · [`resyn2`](resyn2.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
