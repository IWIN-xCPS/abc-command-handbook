# `inv_min`

[English](../../en/commands/inv_min.md)

尝试删除不变式中的冗余子句或文字。

![候选不变式示例 → 去掉 c 或去掉 b → 重新检查归纳性 · 删除子句 c 会扩大状态集合，删除第一个子句中的文字 b 则缩小集合。两种修改都可能使证明失效。](../figures/inv_min.svg)

## 何时用

每次缩小后用 inv_check 重新验证。

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
inv_min
```

## 工作原理

删除子句会放宽合取式，从某个子句删除文字则会收紧它。两类修改都需重新检查归纳性。

时序验证从初始寄存器状态出发，沿转移关系检查坏输出。有限帧展开寻找短反例，归纳证明则需要覆盖后续所有步。

## 参数

```text
inv_min [-lvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-l` | 切换以文字数代替子句数作为最小化目标 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

核对初始状态、约束和坏输出极性。在帧数上限内没有反例仍可能在后面失败。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L105) · [`Abc_CommandInvMin`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L2023)

处理函数中出现的符号 · [`Pdr_InvMinimize`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L2025) · [`Pdr_InvMinimizeLits`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L2026) · [`Wlc_AbcGetInv`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L2051)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [术语表](../glossary.md)
