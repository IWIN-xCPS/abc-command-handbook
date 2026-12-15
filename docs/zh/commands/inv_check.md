# `inv_check`

[English](../../en/commands/inv_check.md)

在 GIA 工作区的设计上核验会话中的不变式是否具有归纳性。

![包含所有初态 → 每次转移后仍然成立 → 排除所有坏状态 · I 是候选不变式，T 是状态转移关系。仅通过初态检查仍不能保证后续周期安全。](../figures/inv_check.svg)

## 何时用

拿到一个候选不变式后，检查它能否从当前状态一直保持到下一状态。

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
inv_check
```

## 工作原理

一个安全不变式应覆盖初态、在转移下封闭，并排除坏状态。三项缺一都不能构成安全证明。

时序验证从初始寄存器状态出发，沿转移关系检查坏输出。有限帧展开寻找短反例，归纳证明则需要覆盖后续所有步。

## 参数

```text
inv_check [-vh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

核对初始状态、约束和坏输出极性。在帧数上限内没有反例仍可能在后面失败。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L102) · [`Abc_CommandInvCheck`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L1830)

处理函数中出现的符号 · [`Pdr_InvCheck`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L1833) · [`Abc_CommandInvMin`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L1851) · [`Wlc_AbcGetInv`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L1854)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [术语表](../glossary.md)
