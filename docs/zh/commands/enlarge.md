# `enlarge`

[English](../../en/commands/enlarge.md)

把若干步内能到达目标的前驱状态并入验证目标，改变后续可达性搜索的起点。

![原始目标状态集 → 加入有限步内的前驱 → 扩大可达性检查目标](../figures/enlarge.svg)

## 何时用

本例在普通工作区的与反相图（AIG）上操作。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md)

## 快速上手

```abc
read examples/flows/safe.blif
strash
enlarge -F 2
print_stats
```

输出示例

```text
interlock                     : i/o =    2/    1  lat =    2  and =      3  lev =  2
```

## 工作原理

示例的 `i/o` 变成 `2/1`，寄存器数仍为 2。额外输入给展开的时间步提供独立取值。

时序验证从初始寄存器状态出发，沿转移关系检查坏输出。有限帧展开寻找短反例，归纳证明则需要覆盖后续所有步。

## 参数

```text
enlarge [-F <num>] [-vh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-F <num>` | 展开的时间帧数，须大于 0 | 5 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

核对初始状态、约束和坏输出极性。在帧数上限内没有反例仍可能在后面失败。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L84) · [`Abc_CommandEnlarge`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L199)

处理函数中出现的符号 · [`Abc_NtkDarEnlarge`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L205)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
