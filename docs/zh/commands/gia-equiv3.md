# `&equiv3`

[English](../../en/commands/gia-equiv3.md)

利用稀有状态仿真筛除时序等价猜想，可调整每轮向量规模与重启间隔。

![候选信号对 → 仿真稀有状态 → 排除响应不同的信号对](../figures/gia-equiv3.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/flows/bug.blif
strash
&get
&equiv3 -F 4 -R 2 -v
```

输出示例

```text
Rarity equiv filtering with 50 words, 4 frames, 2 rounds, 0 seed, and 0 sec timeout.
Initial  :  Equiv classes: Const1 =     3. Class =     0. Lit =     3.
Round   0:  Equiv classes: Const1 =     0. Class =     0. Lit =     0.
All equivalences are refined away.
```

## 工作原理

`-F 4 -R 2` 允许最多两轮，每轮模拟 4 帧。若首轮就排除了所有候选，便无需再探索第二轮。

结构选择把功能相同的不同子图保留在同一个等价类中，让后续映射器拥有更多实现候选。

## 参数

```text
&equiv3 [-FWRSNT num] [-mxlvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-F num` | 有界模型检查的最大时帧数 | 20 |
| `-W num` | 仿真使用的字数 | 50 |
| `-B num` | 源码 · 设置非负的分桶大小 | — |
| `-R num` | 最大仿真轮数 | 0 |
| `-S num` | 重启前的轮数 | 0 |
| `-N num` | 随机种子（1 ≤ num ≤ 1000） | 0 |
| `-T num` | 所有轮次合计运行时限（秒） | 0 |
| `-m` | 切换比较电路（miter）与一般电路模式 | circuit |
| `-x` | 切换是否利用当前反例细化候选 | 否 |
| `-l` | 切换是否仅考虑寄存器输出之间的等价关系 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

候选会增加图中节点。以相同映射参数比较最终面积和深度，并检查中间步骤是否保留选择。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L127) · [`Abc_CommandAbc9Equiv3`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L2489)

处理函数中出现的符号 · [`Ssw_RarSignalFilterGia`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L2491) · [`Ssw_RarSetDefaultParams`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L2494)

[`dch`](dch.md) · [`&dch`](gia-dch.md) · [`if`](if.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
