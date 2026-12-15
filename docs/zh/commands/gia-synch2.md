# `&synch2`

[English](../../en/commands/gia-synch2.md)

通过多种综合结果构造结构选择，允许后续映射器利用不同的局部边界。

![多种综合结果 → 收集结构选择 → 提供新的割边界](../figures/gia-synch2.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&synch2
&ps
```

输出示例

```text
pilot    : i/o =     10/      3  and =      39  lev =    7 (   3.67)  mem = 0.00 MB  ch =    5
cst =       0  cls =      4  lit =       5  unused =      40  proof =     0
```

## 工作原理

示例中 `ch = 5`，含备选结构的图增至 39 个与节点。应在映射选择之后再评价成本。

结构选择把功能相同的不同子图保留在同一个等价类中，让后续映射器拥有更多实现候选。

## 参数

```text
&synch2 [-WCSKR num] [-frvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-W num` | 仿真用机器字数上限 | 8 |
| `-C num` | 每个节点的最大冲突次数 | 100 |
| `-S num` | SAT 变量数上限 | 5000 |
| `-K num` | 后续映射的目标 LUT 宽度 | 6 |
| `-R num` | 延迟放宽比例（num ≥ 0） | 20 |
| `-f` | 切换轻量逻辑综合 | 否 |
| `-r` | 切换跳过含冗余支持变量的结构选择 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

候选会增加图中节点。以相同映射参数比较最终面积和深度，并检查中间步骤是否保留选择。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L133) · [`Abc_CommandAbc9Synch2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L3813)

处理函数中出现的符号 · [`Gia_ManAigSynch2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L3815) · [`Dch_ManSetDefaultParams`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L3821) · [`Abc_CommandAbc9Dch`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L3900)

[`dch`](dch.md) · [`&dch`](gia-dch.md) · [`if`](if.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
