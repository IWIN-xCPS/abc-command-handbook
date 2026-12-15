# `&edge`

[English](../../en/commands/gia-edge.md)

为映射后的 LUT 网络分配专用连接边并评估延迟。若要从打包结果恢复边，需要已有打包信息。

![已映射 LUT 网络 → 分配专用连接 → 评估路径延迟 · 本例在延迟上限 2 时能找到接线方案，收紧到 1 就无解。](../figures/gia-edge.svg)

## 何时用

本例先把电路映射到查找表（LUT），再使用映射结果。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md) → [`&if`](gia-if.md)

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&if -K 4
&edge -v
```

输出示例

```text
Running SatEdge with starting delay 3 and edge 1 (edge vars 4, total vars 11)
Delay constraints = 10. Edge constraints = 2. Time =     0.00 sec
Solution with delay  3 and     1 edges exists. Conf =        3.  Time =     0.00 sec
Solution with delay  2 and     1 edges exists. Conf =        0.  Time =     0.00 sec
Proved UNSAT for delay 1.  Time =     0.00 sec
```

## 工作原理

例中延迟 2 有可行分配，延迟 1 则报 `UNSAT`。这个结论只针对当前映射和连接约束下的延迟目标。

一个 K 输入 LUT 能实现至多依赖 K 个叶节点的函数。映射时选择一组局部函数，覆盖输出所需的逻辑。

## 参数

```text
&edge [-CDFE num] [-rpomdvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-C num` | SAT 求解器冲突次数上限（0 表示不启用此限制） | 0 |
| `-D num` | 延迟上限 | 0 |
| `-F num` | 扇出数超过此值时跳过该边 | 0 |
| `-E num` | 边数上限（1 ≤ num ≤ 2） | 1 |
| `-r` | 切换是否使用逆序 | 否 |
| `-p` | 切换是否根据打包结果推导边 | 否 |
| `-o` | 切换是否使用旧算法 | 否 |
| `-m` | 切换是否将边分配与映射结合 | 否 |
| `-d` | 切换是否动态添加子句 | 是 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

固定 K 和输入网络，再对比 LUT 数与层数。多用几张表有时能缩短关键路径。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L127) · [`Abc_CommandAbc9Edge`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L5439)

处理函数中出现的符号 · [`Edg_ManAssignEdgeNew`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L5441) · [`Seg_ManComputeDelay`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L5442) · [`Sle_ManExplore`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L5443) · [`Gia_ManHasMapping`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L5525) · [`Gia_ManLutSizeMax`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L5530)

[`if`](if.md) · [`&if`](gia-if.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
