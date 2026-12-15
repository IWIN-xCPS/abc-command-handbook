# `&equiv2`

[English](../../en/commands/gia-equiv2.md)

用多轮有界检查筛选时序等价候选。可限定为寄存器输出，或用已有反例细化。

![时序等价候选 → 检查有限帧轨迹 → 剔除已否定的节点对](../figures/gia-equiv2.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/flows/bug.blif
strash
&get
&equiv2 -F 4 -R 2 -v
```

输出示例

```text
Round   0:
Initial    : Equiv classes: Const1 =     3. Class =     0. Lit =     3.
Frame    0 : Equiv classes: Const1 =     3. Class =     0. Lit =     3.
…
Round   1:
All equivalences are refined away.
```

## 工作原理

`All equivalences are refined away` 表示反例已把候选关系全部排除。这次检查没有留下可供合并的等价对。

结构选择把功能相同的不同子图保留在同一个等价类中，让后续映射器拥有更多实现候选。

## 参数

```text
&equiv2 [-FCRTS num] [-xlvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-F num` | 有界模型检查的最大时帧数 | 20 |
| `-C num` | 每个节点的最大冲突次数 | 500 |
| `-R num` | 有界模型检查的最大轮数 | 10 |
| `-T num` | 所有轮次合计运行时限（秒） | 0 |
| `-S num` | 单轮运行时限（秒） | 0 |
| `-x` | 切换是否利用当前反例细化候选 | 否 |
| `-l` | 切换是否仅考虑寄存器输出之间的等价关系 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

候选会增加图中节点。以相同映射参数比较最终面积和深度，并检查中间步骤是否保留选择。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L126) · [`Abc_CommandAbc9Equiv2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L2346)

处理函数中出现的符号 · [`Ssw_SignalFilterGia`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L2348)

[`dch`](dch.md) · [`&dch`](gia-dch.md) · [`if`](if.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
