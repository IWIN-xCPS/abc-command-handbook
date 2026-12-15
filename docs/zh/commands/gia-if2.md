# `&if2`

[English](../../en/commands/gia-if2.md)

直接在 GIA 上枚举优先割并恢复 LUT 面积。带结构选择的图默认只保留四个非平凡割，并剔除无关变量。

![GIA 节点 → 排序并筛选优先割 → 回收 LUT 面积 · 每种 LUT 的数量乘以实际使用的引脚数，再相加得到 2 + 6 + 16 = 24 条边。](../figures/gia-if2.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&if2 -K 4
&ps -l
```

输出示例

```text
pilot    : i/o =     10/      3  and =      20  lev =    7 (   5.33)  mem = 0.00 MB
Mapping (K=4)  :  lut =      7  edge =      24  lev =    3 (2.00)  mem = 0.00 MB
LUT = 7 : 2=1 14.3 %  3=2 28.6 %  4=4 57.1 %  Ave = 3.43
```

## 工作原理

读 `&ps -l` 的分布可以复核连线数。示例里 1 个二输入、2 个三输入和 4 个四输入 LUT 共用 2 + 6 + 16 = 24 个输入端。

一个 K 输入 LUT 能实现至多依赖 K 个叶节点的函数。映射时选择一组局部函数，覆盖输出所需的逻辑。

## 参数

```text
&if2 [-KCFA num] [-D float] [-madvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-K num` | LUT 输入数（2 ≤ num ≤ 6） | 6 |
| `-C num` | 非平凡割的数量上限（1 ≤ num ≤ 32） | 3 |
| `-F num` | 初始化后的面积流轮数 | 1 |
| `-A num` | 精确面积恢复迭代次数 | 1 |
| `-D float` | 设置映射延迟约束 | best found |
| `-m` | 切换真值表割和支持集最小化 | 否 |
| `-a` | 切换仅优化面积的映射模式 | 否 |
| `-d` | 切换保留延迟优先的备选方案 | 是 |
| `-v` | 切换详细信息输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

固定 K 和输入网络，再对比 LUT 数与层数。多用几张表有时能缩短关键路径。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L116) · [`Abc_CommandAbc9If2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L3838)

处理函数中出现的符号 · [`If2_ManSetDefaultPars`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L3846) · [`Gia_ManHasChoices`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L3849) · [`If2_ManPerformMapping`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L3900)

[`if`](if.md) · [`&if`](gia-if.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
