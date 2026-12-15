# `&if3`

[English](../../en/commands/gia-if3.md)

在延迟约束下回收 LUT 面积，用构造时就能确认等价的备选实现和面向 LUT 的再综合扩大搜索。

![延迟目标 → 重新综合 LUT 候选 → 在延迟约束内回收面积 · 虽然底层有五层与节点，映射后只有两层 LUT。比较 FPGA 深度应看 Mapping 行。](../figures/gia-if3.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&if3 -K 4
&ps
```

输出示例

```text
pilot    : i/o =     10/      3  and =      25  lev =    5 (   4.33)  mem = 0.00 MB
Mapping (K=4)  :  lut =      7  edge =      24  lev =    2 (1.67)  mem = 0.00 MB
```

## 工作原理

示例先报 25 个与节点、5 层，再报 7 个 LUT、2 层。评估 FPGA 逻辑深度时看 `Mapping` 行的 `lev`。

一个 K 输入 LUT 能实现至多依赖 K 个叶节点的函数。映射时选择一组局部函数，覆盖输出所需的逻辑。

## 参数

```text
&if3 [-KCFAR num] [-D float] [-madrspvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-K num` | 帮助记录 · LUT 输入数（2 ≤ num ≤ 6） | 6 |
| `-C num` | 帮助记录 · 初始映射的割数上限（1 ≤ num ≤ 32） | 8 |
| `-F num` | 帮助记录 · 初始映射的面积流轮数 | 2 |
| `-A num` | 帮助记录 · 初始映射的精确面积恢复轮数 | 1 |
| `-R num` | 帮助记录 · 考虑依赖次序的共享恢复轮数 | 0 |
| `-D float` | 帮助记录 · 设置映射延迟约束 | best found |
| `-m` | 帮助记录 · 切换真值表割和支持集最小化 | 是 |
| `-a` | 帮助记录 · 切换仅优化面积的映射模式 | 否 |
| `-d` | 帮助记录 · 切换保留延迟优先的备选方案 | 是 |
| `-r` | 帮助记录 · 切换反向精确面积恢复 | 是 |
| `-s` | 帮助记录 · 切换使用构造时已证明等价的综合备选 | 是 |
| `-p` | 帮助记录 · 切换 LUT 网络再综合 | 是 |
| `-v` | 帮助记录 · 切换详细信息输出 | 否 |
| `-h` | 帮助记录 · 显示命令用法 | — |

## 易错点

固定 K 和输入网络，再对比 LUT 数与层数。多用几张表有时能缩短关键路径。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L117) · [`Abc_CommandAbc9If3`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L4062)

处理函数中出现的符号 · [`Abc_CommandAbc9If3Int`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L4064)

[`if`](if.md) · [`&if`](gia-if.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
