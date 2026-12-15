# `&choice`

[English](../../en/commands/gia-choice.md)

将经组合等价检查的结构作为备选保留，供支持选择节点的映射器使用。

![备选结构 → 证明函数相同 → 保留供映射选择的实现 · 相同函数可以有不同拓扑。保留多种结构，映射时才能选择代价更低的覆盖。](../figures/gia-choice.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&choice
&ps
```

输出示例

```text
pilot    : i/o =     10/      3  and =      39  lev =    6 (   3.67)  mem = 0.00 MB
cst =       0  cls =      6  lit =       6  unused =      37  proof =     0
```

## 工作原理

示例中 `cls = 6` 表示六个等价类。保留备选结构使图达到 39 个 AND，实际代价还要看映射器选择了哪些节点。

结构选择把功能相同的不同子图保留在同一个等价类中，让后续映射器拥有更多实现候选。

## 参数

```text
&choice [-C num] [-cvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-C num` | 每个节点的最大冲突次数 | 1000 |
| `-c` | 切换是否使用基于电路的 SAT 求解器 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

候选会增加图中节点。以相同映射参数比较最终面积和深度，并检查中间步骤是否保留选择。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L129) · [`Abc_CommandAbc9Choice`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L2796)

处理函数中出现的符号 · [`Cec_ManChcSetDefaultParams`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L2801) · [`Cec_ManChoiceComputation`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L2833)

[`dch`](dch.md) · [`&dch`](gia-dch.md) · [`if`](if.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
