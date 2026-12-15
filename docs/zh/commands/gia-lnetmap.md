# `&lnetmap`

[English](../../en/commands/gia-lnetmap.md)

按输出分组试验 LNet 的专用 LUT 映射。返回的逻辑网络写到普通工作区，可用 `print_stats` 查看。

![分组后的 GIA 输出 → 用 LNet 做 LUT 映射 → 普通工作区网络](../figures/gia-lnetmap.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&lnetmap -O 1
```

## 工作原理

组宽 `-O` 必须整除组合输出数，且不能超过 64。三输出电路可选 1 或 3，选 2 会在分组前触发断言。

一个 K 输入 LUT 能实现至多依赖 K 个叶节点的函数。映射时选择一组局部函数，覆盖输出所需的逻辑。

## 参数

```text
&lnetmap [-IO num] [-fxvh] <file>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-I num` | 输入支持集大小 | 6 |
| `-O num` | 输出分组大小 | 2 |
| `-f` | 切换使用固定原语 | 否 |
| `-x` | 切换另一种计算方法 | 是 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

固定 K 和输入网络，再对比 LUT 数与层数。多用几张表有时能缩短关键路径。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L130) · [`Abc_CommandAbc9LNetMap`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L5830)

处理函数中出现的符号 · [`Gia_ManPerformLNetMap`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L5832) · [`Abc_CommandAbc9BCore`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L5882)

[`if`](if.md) · [`&if`](gia-if.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
