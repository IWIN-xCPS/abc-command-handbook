# `&iff`

[English](../../en/commands/gia-iff.md)

在已有 LUT 映射上试验结构化 LUT 实现。需要当前 LUT 库来评估候选。四输入 LUT 打包需要最大输入数为 7 或 10 的库。

![映射后的图与 LUT 库 → 尝试结构化 LUT → 评估打包选择 · 第二个 LUT 的一个引脚接收第一个 LUT 的输出，因此至多容纳七个不同的外部输入。](../figures/gia-iff.svg)

## 何时用

示例准备步骤 · [`read_lut`](read_lut.md) → [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md) → [`&if`](gia-if.md)

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
read_lut packing7.lut
read examples/pilot.blif
strash
&get
&if -K 4
&iff -v
```

## 工作原理

两块四输入 LUT 串接时，后一块的一个端口接前一块，最多还剩 4 + 3 = 7 个外部输入。再接一块最多增至 10 个。

一个 K 输入 LUT 能实现至多依赖 K 个叶节点的函数。映射时选择一组局部函数，覆盖输出所需的逻辑。

## 参数

```text
&iff [-vh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-v` | 切换优化摘要输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

固定 K 和输入网络，再对比 LUT 数与层数。多用几张表有时能缩短关键路径。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L114) · [`Abc_CommandAbc9Iff`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L3690)

处理函数中出现的符号 · [`Gia_ManIffTest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L3692) · [`Gia_ManHasMapping`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L3713)

[`if`](if.md) · [`&if`](gia-if.md) · [`print_stats`](print_stats.md) · [`read_lut`](read_lut.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
