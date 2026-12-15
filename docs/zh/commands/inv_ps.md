# `inv_ps`

[English](../../en/commands/inv_ps.md)

汇总归纳不变式的规模，适合在 inv_min 前后比较子句与文字数量。

![不变式示例 → 分离两个子句 → 统计文字的出现次数 · 第一个子句含两个文字，第二个含一个。评价 inv_min 时要同时比较子句数和文字数。](../figures/inv_ps.svg)

## 何时用

想知道精简后的不变式有没有变小，比较前后的子句数和文字数。

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
inv_ps
```

## 工作原理

子句数描述约束条数，文字数描述这些子句中出现的变量总次数。二者可以独立变化。

时序验证从初始寄存器状态出发，沿转移关系检查坏输出。有限帧展开寻找短反例，归纳证明则需要覆盖后续所有步。

## 参数

```text
inv_ps [-vh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

核对初始状态、约束和坏输出极性。在帧数上限内没有反例仍可能在后面失败。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L100) · [`Abc_CommandInvPs`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L1730)

处理函数中出现的符号 · [`Pdr_InvCounts`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L1732) · [`Wlc_NtkPrintInvStats`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L1733) · [`Wlc_AbcGetNtk`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L1734) · [`Wlc_AbcGetInv`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L1756)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [术语表](../glossary.md)
