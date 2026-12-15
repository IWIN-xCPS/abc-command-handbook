# `src_rs`

[English](../../en/commands/src_rs.md)

从结构哈希开始，按 6、9、12 个割叶依次尝试重代入。每次替换允许新增两个节点并放宽层级约束。

![先搜索至多 6 叶的割 → 上限扩大到 9 叶 → 再扩大到 12 叶 · 每次重代入最多允许新建两个节点。图中的点表示割输入数的上限，实际可少于此数。](../figures/src_rs.svg)

## 何时用

示例准备步骤 · [`read`](read.md)

在手册根目录启动 ABC。先输入 `source abc.rc` 加载脚本，再用 `alias src_rs` 查看它依次执行哪些命令。

## 快速上手

```abc
read examples/pilot.blif
src_rs
print_stats
```

输出示例

```text
pilot                         : i/o =   10/    3  lat =    0  and =     20  lev =  7
```

## 工作原理

`-N 2` 给每次替换最多两个新节点的额度。若要获得正收益，替换后必须删掉更多旧节点，示例结束时仍有 20 个 AND、7 层。

```text
st
rs -K 6 -N 2 -l
rs -K 9 -N 2 -l
rs -K 12 -N 2 -l
```

## 参数

这是 `abc.rc` 中的命令序列。要改参数，展开后修改对应步骤，再逐条执行。

## 易错点

执行前检查别名展开、文件路径和覆盖行为。排错时分步执行并记录统计。

## 源码与延伸阅读

[脚本定义](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/abc.rc#L132)

[`strash`](strash.md) · [`resub`](resub.md) · [`alias`](alias.md) · [`source`](source.md) · [`resyn2`](resyn2.md) · [`read`](read.md) · [术语表](../glossary.md)
