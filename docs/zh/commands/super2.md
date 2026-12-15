# `super2`

[English](../../en/commands/super2.md)

只用二输入与门和反相器构造小型超级门候选，便于研究层数与输入宽度限制。

![三个输入、两层逻辑 → 比较尝试数与计算数 → 文件名记录了规模限制 · 第 2 层的 Tried 为 496，Computed 为 63。每次尝试不一定产生新结果。](../figures/super2.svg)

## 何时用

试着限制门的层数，观察还能用与门和反相器组合出哪些函数。

## 快速上手

```abc
super2 -I 3 -L 2
```

生成文件 · `superI3L2`

输出示例

```text
Computing supergates for 3 inputs and 2 levels:
Level 1:  Tried =      28.  Computed =      16.  Runtime =     0.00 sec
Level 2:  Tried =     496.  Computed =      63.  Runtime =     0.00 sec
Writing the output file...
Sorting =     0.00 sec
The supergates are written into file "superI3L2" (0.00 MB).
```

## 工作原理

示例第二层尝试 496 次，`Computed` 报告 63。输出文件 `superI3L2` 的名称记录三输入、两层的搜索限制。

标准单元库把布尔函数关联到具体门及其面积和时序模型。可用门型和输入极性会影响可行匹配。

## 参数

```text
super2 [-IL num] [-vh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-I num` | 超级门的最大输入数 | 4 |
| `-L num` | 门树的最大逻辑层数 | 3 |
| `-v` | 启用详细输出 | — |
| `-h` | 显示帮助信息 | — |

## 易错点

先确认所需的库格式和驱动条件。同一网表使用不同库得到的面积与延时不能直接比较。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/super/super.c#L51) · [`Super_CommandSupergatesAnd`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/super/super.c#L82)

处理函数中出现的符号 · [`Super2_Precompute`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/super/super.c#L124)

[`read_genlib`](read_genlib.md) · [`map`](map.md) · [`unmap`](unmap.md) · [术语表](../glossary.md)
