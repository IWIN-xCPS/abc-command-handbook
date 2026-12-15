# `l2ssim`

[English](../../en/commands/l2ssim.md)

使用带仿真处理的活性转安全变换，先确认设计中的活性和公平性输出能被识别。

![活性与公平性端口 → 结合仿真转为安全检查 → 核对新增寄存器](../figures/l2ssim.svg)

## 何时用

示例准备步骤 · [`read`](read.md)

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
read properties.aig
l2ssim
```

## 工作原理

输出会分别列出变换前后的主输入、主输出与寄存器数。比较额外状态开销时，查寄存器一行比仅看端口数更直接。

时序验证从初始寄存器状态出发，沿转移关系检查坏输出。有限帧展开寻找短反例，归纳证明则需要覆盖后续所有步。

## 参数

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-1` | 源码 · 切换单步循环 | — |

## 易错点

核对初始状态、约束和坏输出极性。在帧数上限内没有反例仍可能在后面失败。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L113) · [`Abc_CommandAbcLivenessToSafetySim`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/live/liveness_sim.c#L754)

处理函数中出现的符号 · [`Abc_NtkStrash`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/live/liveness_sim.c#L775) · [`Abc_NtkToDar`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/live/liveness_sim.c#L777) · [`Aig_ManPrintStats`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/live/liveness_sim.c#L790) · [`Saig_ManPiNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/live/liveness_sim.c#L792) · [`Saig_ManPoNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/live/liveness_sim.c#L793)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [`read`](read.md) · [术语表](../glossary.md)
