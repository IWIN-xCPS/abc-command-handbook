# `inv_print`

[English](../../en/commands/inv_print.md)

打印会话当前保存的归纳不变式，便于把子句对应到寄存器条件。

![以一个子句为例 → 让两个文字均为假 → 找出被排除的状态 · 仅当每个文字都为假时，状态才违反该子句。这里被排除的状态是 q₀q₁ = 01。](../figures/inv_print.svg)

## 何时用

想查明一个不变式具体排除了哪些寄存器取值时使用。

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
inv_print
```

## 工作原理

每个子句排除一组状态赋值。根据文字的正负相位，把被排除的组合还原到寄存器。

时序验证从初始寄存器状态出发，沿转移关系检查坏输出。有限帧展开寻找短反例，归纳证明则需要覆盖后续所有步。

## 参数

```text
inv_print [-vh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

核对初始状态、约束和坏输出极性。在帧数上限内没有反例仍可能在后面失败。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L101) · [`Abc_CommandInvPrint`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L1785)

处理函数中出现的符号 · [`Pdr_InvPrint`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L1787) · [`Wlc_AbcGetInv`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L1803) · [`Abc_CommandInvPs`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L1805)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [术语表](../glossary.md)
