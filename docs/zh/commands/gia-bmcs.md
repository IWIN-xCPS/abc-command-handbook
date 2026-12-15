# `&bmcs`

[English](../../en/commands/gia-bmcs.md)

在时序图上逐帧搜索失败输出。可限制冲突或并行求解器数量，本版最多同时使用四个求解器。

![时序图 → 逐帧求解 → 定位失败输出 · 本例唯一的输出已判定，原因是找到了失败轨迹，安全性已被否定。](../figures/gia-bmcs.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/flows/bug.blif
strash
&get
&bmcs -F 5
```

输出示例

```text
Output 0 was asserted in frame  2 (solved 1 out of 1 outputs).  Time =     0.00 sec
```

## 工作原理

`solved 1 out of 1 outputs` 统计已处理的输出。本例上文写明输出在第 2 帧被置位，说明性质失败。

时序验证从初始寄存器状态出发，沿转移关系检查坏输出。有限帧展开寻找短反例，归纳证明则需要覆盖后续所有步。

## 参数

```text
&bmcs [-PCFAT num] [-gcevwh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-P num` | 并行求解器数量 | 1 |
| `-C num` | SAT 求解器的冲突次数上限 | 0 |
| `-F num` | 最大时帧数 | 0 |
| `-A num` | 额外展开的时帧数 | 1 |
| `-T num` | 近似超时时间（秒） | 0 |
| `-g` | 切换是否使用 Gilles Audemard 和 Laurent Simon 开发的 Glucose 3.0 | Satoko |
| `-c` | 使用 CaDiCaL 配合 -g 的时帧构建器（单求解器） | 否 |
| `-e` | 切换是否消去变量 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-w` | 切换展开过程的信息输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

核对初始状态、约束和坏输出极性。在帧数上限内没有反例仍可能在后面失败。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L141) · [`Abc_CommandAbc9SBmc`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L4945)

处理函数中出现的符号 · [`Bmcs_ManPerform`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L4947) · [`Bmcg_ManPerform`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L4948) · [`Abc_CommandAbc9Bmcs`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L5055) · [`Bmcg_ManPerformCadical`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L5069)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
