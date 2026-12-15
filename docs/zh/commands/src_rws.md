# `src_rws`

[English](../../en/commands/src_rws.md)

交替重写和重代入，逐步把割上限从 6 增到 12。与 `src_rw` 对照可观察重代入的额外作用。

![重写后以 6 叶割重代入 → 允许零收益重写后改用 9 叶 → 再将上限扩大到 12 叶 · rwz 允许没有即时收益的替换。每轮重代入都使用前一步重写过的图。](../figures/src_rws.svg)

## 何时用

示例准备步骤 · [`read`](read.md)

在手册根目录启动 ABC。先输入 `source abc.rc` 加载脚本，再用 `alias src_rws` 查看它依次执行哪些命令。

## 快速上手

```abc
read examples/pilot.blif
src_rws
print_stats
```

输出示例

```text
pilot                         : i/o =   10/    3  lat =    0  and =     20  lev =  5
```

## 工作原理

本例交替操作后得到 20 个 AND、5 层，与只跑 `src_rw` 相同。两项统计相同仍可能有不同的局部连接，映射后可再比较 LUT 数。

```text
st
rw -l
rs -K 6 -N 2 -l
rwz -l
rs -K 9 -N 2 -l
rwz -l
rs -K 12 -N 2 -l
```

## 参数

这是 `abc.rc` 中的命令序列。要改参数，展开后修改对应步骤，再逐条执行。

## 易错点

执行前检查别名展开、文件路径和覆盖行为。排错时分步执行并记录统计。

## 源码与延伸阅读

[脚本定义](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/abc.rc#L133)

[`strash`](strash.md) · [`rewrite`](rewrite.md) · [`resub`](resub.md) · [`alias`](alias.md) · [`source`](source.md) · [`resyn2`](resyn2.md) · [`read`](read.md) · [术语表](../glossary.md)
