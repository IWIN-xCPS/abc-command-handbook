# `&dch2`

[English](../../en/commands/gia-dch2.md)

从快速综合产生的多份电路快照建立结构选择。两份使用优化图，三份时还纳入原图。

![综合快照 → 匹配等价节点 → 可供选择的实现 · 22 个与节点包含备选结构。映射后才能判断实际采用了哪些结构。](../figures/gia-dch2.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&dch2
&ps
```

输出示例

```text
pilot    : i/o =     10/      3  and =      22  lev =    4 (   3.67)  mem = 0.00 MB  ch =    1
cst =       0  cls =      1  lit =       1  unused =      30  proof =     0
```

## 工作原理

示例的 `ch = 1` 表明保留了结构选择。`and = 22` 包含备选逻辑，评估面积时应再看映射实际用了多少个 LUT。

结构选择把功能相同的不同子图保留在同一个等价类中，让后续映射器拥有更多实现候选。

## 参数

```text
&dch2 [-NCS num] [-lvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-N num` | 快照数，取 2 或 3 | 2 |
| `-C num` | 主要冲突次数上限（同一快照内） | 100 |
| `-S num` | 次要冲突次数上限（跨快照） | 30 |
| `-l` | 切换是否在综合中保持逻辑层数 | 是 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

候选会增加图中节点。以相同映射参数比较最终面积和深度，并检查中间步骤是否保留选择。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L141) · [`Abc_CommandAbc9Dch2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L3919)

处理函数中出现的符号 · [`Gia_ManDch2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L3921) · [`Gia_ManHasChoices`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L3957) · [`Gia_ManMuxNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L3957) · [`Gia_ManXorNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L3958) · [`Gia_ManBufNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L3958)

[`dch`](dch.md) · [`&dch`](gia-dch.md) · [`if`](if.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
