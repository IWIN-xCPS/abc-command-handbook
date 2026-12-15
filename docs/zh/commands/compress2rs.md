# `compress2rs`

[English](../../en/commands/compress2rs.md)

在压缩脚本中穿插从六叶到十二叶的重代入搜索，允许用额外深度换取共享。

![放宽层级约束 → 以 6 至 12 叶的割重代入 → -N 2 允许新增两个节点](../figures/compress2rs.svg)

## 何时用

本例在普通工作区的与反相图（AIG）上操作。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md)

别名与简写 · `c2rs`

在手册根目录启动 ABC。先输入 `source abc.rc` 加载脚本，再用 `alias compress2rs` 查看它依次执行哪些命令。

## 快速上手

```abc
read examples/pilot.blif
strash
compress2rs
print_stats
```

输出示例

```text
pilot                         : i/o =   10/    3  lat =    0  and =     19  lev =  5
```

## 工作原理

每种割规模都安排了带 `-N 2` 的重代入，允许新建至多两个节点来换掉更大的旧逻辑。试例得到 19 个 AND、5 层。

```text
b -l
rs -K 6 -l
rw -l
rs -K 6 -N 2 -l
rf -l
rs -K 8 -l
b -l
rs -K 8 -N 2 -l
rw -l
rs -K 10 -l
rwz -l
rs -K 10 -N 2 -l
b -l
rs -K 12 -l
rfz -l
rs -K 12 -N 2 -l
rwz -l
b -l
```

## 参数

这是 `abc.rc` 中的命令序列。要改参数，展开后修改对应步骤，再逐条执行。

## 易错点

执行前检查别名展开、文件路径和覆盖行为。排错时分步执行并记录统计。

## 源码与延伸阅读

[脚本定义](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/abc.rc#L136)

[`balance`](balance.md) · [`resub`](resub.md) · [`rewrite`](rewrite.md) · [`refactor`](refactor.md) · [`alias`](alias.md) · [`source`](source.md) · [`resyn2`](resyn2.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
