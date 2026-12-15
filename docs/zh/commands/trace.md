# `trace`

[English](../../en/commands/trace.md)

沿 LUT 网络传播延迟并定位关键路径。比较不同映射时应固定单位延迟或 LUT 库模型。

![两路到达时间为 2 和 5 → 各引脚增加单位延迟 → 较晚路径决定输出时间为 6 · 对一个 LUT，分别将各输入到达时间加上引脚延迟，再取最大值。这个局部例子说明了较晚输入为何决定时序。](../figures/trace.svg)

## 何时用

本例使用普通工作区中已映射到查找表的网络。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`if`](if.md)

## 快速上手

```abc
read examples/pilot.blif
strash
if -K 4
trace
```

输出示例

```text
Max delay =   3.00. Delay trace using unit-delay model:
  1 lev :     3  ( 42.86 %)
  2 lev :     6  ( 85.71 %)
  3 lev :     7  (100.00 %)
```

## 工作原理

各行按层级累计节点数。示例显示 `3、6、7`，因此第一层有 3 个节点，第二层新增 3 个，第三层只新增 1 个。

沿逻辑路径累计延时可以估算到达时间。要求时间与到达时间之差为裕量，负值提示约束未满足。

## 参数

```text
trace [-lvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-l` | 在单位延迟与 LUT 库延迟之间切换 | unit |
| `-v` | 切换优化摘要输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

先核对时间单位、负载和约束。层数只反映结构，无法代替带库的延时分析。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L96) · [`Abc_CommandTrace`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L633)

处理函数中出现的符号 · [`Abc_NtkDelayTracePrint`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L639)

[`map`](map.md) · [`print_level`](print_level.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`strash`](strash.md) · [`if`](if.md) · [术语表](../glossary.md)
