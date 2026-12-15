# `muxes`

[English](../../en/commands/muxes.md)

将局部 BDD 的变量分支实现成多路选择器，观察决策图如何对应硬件。

![决策节点 a → 读出低分支和高分支 → 用多路选择器选择 · 对于 a ∧ b，低分支接常量 0，高分支接 b，用 a 作为选择信号。](../figures/muxes.svg)

## 何时用

示例准备步骤 · [`read`](read.md) → [`bdd`](bdd.md)

## 快速上手

```abc
read examples/pilot.blif
bdd
muxes
print_stats
```

输出示例

```text
pilot                         : i/o =   10/    3  lat =    0  nd =    38  edge =     55  cube =    41  lev = 8
```

## 工作原理

BDD 节点对变量 `x` 的低分支和高分支可接成选择器的两个数据输入，`x` 作为选择信号。本例转换后有 38 个节点。

普通逻辑网络的节点可以有多个扇入，并以局部布尔函数描述。换成 SOP 后，每个乘积项对应一个立方体。

## 参数

```text
muxes [-B num] [-gah]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-B <num>` | 折叠过程中活跃 BDD 节点数上限 | 1000000 |
| `-g` | 切换是否显示主输出的全局 BDD | 否 |
| `-a` | 切换是否用代数决策图（ADD）代替二元决策图（BDD） | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

先检查节点函数表示。转成 SOP 时，少量输入也可能展开成大量乘积项。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L136) · [`Abc_CommandMuxes`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L2358)

处理函数中出现的符号 · [`Abc_NtkBddToMuxes`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L2417)

[`sop`](sop.md) · [`strash`](strash.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`bdd`](bdd.md) · [术语表](../glossary.md)
