# `&chainbmc`

[English](../../en/commands/gia-chainbmc.md)

把多轮有界搜索串联起来，跟踪还有哪些输出没有失败轨迹。需要含寄存器的输入。

![尚未判定的输出 → 执行有界搜索 → 保留尚无反例的输出 · 一个输出可能有多条反例轨迹，应分开统计失败输出数和反例数。](../figures/gia-chainbmc.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/flows/bug.blif
strash
&get
&chainbmc -F 4
```

输出示例

```text
Completed a CEX chain with 1 segments, 2 frames, and 1 failed POs (out of 1). Total number of CEXes collected = 2.
```

## 工作原理

日志给出一个片段、两帧和一个失败输出。末行收集到两个反例，不能把该计数当作失败输出数。

时序验证从初始寄存器状态出发，沿转移关系检查坏输出。有限帧展开寻找短反例，归纳证明则需要覆盖后续所有步。

## 参数

```text
&chainbmc [-FC <num>] [-vwh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-F <num>` | 最大时帧数（0 表示不启用此限制） | 200 |
| `-C <num>` | 最大冲突次数（0 表示不启用此限制） | 0 |
| `-v` | 切换详细输出 | 否 |
| `-w` | 切换更详细的信息输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

核对初始状态、约束和坏输出极性。在帧数上限内没有反例仍可能在后面失败。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L145) · [`Abc_CommandAbc9ChainBmc`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L5104)

处理函数中出现的符号 · [`Bmc_ChainTest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L5106)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
