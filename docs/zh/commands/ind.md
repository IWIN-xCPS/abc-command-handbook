# `ind`

[English](../../en/commands/ind.md)

只检查 k 步归纳的归纳步骤。要证明从复位出发的安全性，还需独立验证初始若干拍。

![复位时验证基础情形 → 写出两个次态函数 → 两个次态位的乘积恒为零 · 在 safe.blif 中，两个次态位分别要求 en 和它的反值，无法同时为 1。这个例子一步归纳即可说明安全性。](../figures/ind.svg)

## 何时用

本例在普通工作区的与反相图（AIG）上操作。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md)

## 快速上手

```abc
read examples/flows/safe.blif
strash
ind -F 3
```

输出示例

```text
Networks are equivalent.  Time =     0.01 sec
```

## 工作原理

互锁电路的两个下一状态分别要求 `en` 和 `¬en`。它们不能同时为 1，所以安全关系对下一拍保持成立。

时序验证从初始寄存器状态出发，沿转移关系检查坏输出。有限帧展开寻找短反例，归纳证明则需要覆盖后续所有步。

## 参数

```text
ind [-FCT num] [-uaxvwh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-F num` | 时间帧数上限 | 0 |
| `-C num` | SAT 求解器的冲突次数上限 | 0 |
| `-T num` | 每个输出的运行时间上限（秒） | 0 |
| `-u` | 切换是否按需添加唯一性约束 | 否 |
| `-a` | 切换是否始终添加唯一性约束 | 否 |
| `-x` | 切换是否返回最后一帧的归纳反例 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-w` | 切换额外的详细信息 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

核对初始状态、约束和坏输出极性。在帧数上限内没有反例仍可能在后面失败。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L118) · [`Abc_CommandInduction`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L2335)

处理函数中出现的符号 · [`Abc_NtkDarInduction`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L2347)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
