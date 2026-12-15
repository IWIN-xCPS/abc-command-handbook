# `src_rw`

[English](../../en/commands/src_rw.md)

连续执行三次放宽层级限制的重写，后两次允许零收益替换来改变后续搜索结构。

![放宽层级限制重写 → 再做两轮允许零收益的重写 → 检查最终深度](../figures/src_rw.svg)

## 何时用

示例准备步骤 · [`read`](read.md)

在手册根目录启动 ABC。先输入 `source abc.rc` 加载脚本，再用 `alias src_rw` 查看它依次执行哪些命令。

## 快速上手

```abc
read examples/pilot.blif
src_rw
print_stats
```

输出示例

```text
pilot                         : i/o =   10/    3  lat =    0  and =     20  lev =  5
```

## 工作原理

示例的三轮重写把深度从 7 降到 5，AND 总数仍为 20。放宽层级约束只意味着允许更深的实现，实际结果也可能变浅。

```text
st
rw -l
rwz -l
rwz -l
```

## 参数

这是 `abc.rc` 中的命令序列。要改参数，展开后修改对应步骤，再逐条执行。

## 易错点

执行前检查别名展开、文件路径和覆盖行为。排错时分步执行并记录统计。

## 源码与延伸阅读

[脚本定义](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/abc.rc#L131)

[`strash`](strash.md) · [`rewrite`](rewrite.md) · [`alias`](alias.md) · [`source`](source.md) · [`resyn2`](resyn2.md) · [`read`](read.md) · [术语表](../glossary.md)
