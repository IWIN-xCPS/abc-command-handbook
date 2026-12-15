# `sim`

[English](../../en/commands/sim.md)

用随机输入仿真多拍，尝试快速触发坏输出。仿真没有找到反例时仍需正式证明。

![一段可能的随机输入 → bug.blif 中到达的状态 → 逐帧观察 bad · 连续两拍高电平即可触发这个错误。有限仿真没有碰到这类输入不能证明安全。](../figures/sim.svg)

## 何时用

本例在普通工作区的与反相图（AIG）上操作。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md)

## 快速上手

```abc
read examples/flows/bug.blif
strash
sim -F 4
```

输出示例

```text
Simulation of 4 frames with 8 words asserted output 0 in frame 2. Time =     0.00 sec
```

## 工作原理

输出中的 `4 frames` 是仿真时域，`8 words` 是并行处理的模式字数。第 2 帧命中意味着从第 0 帧出发，经过两次状态转移就能触发输出。

仿真把输入模式通过逻辑传播并采样输出。按位并行可在一次机器字运算中处理多个模式。

## 参数

```text
sim [-FWT num] [-AL file] [-nmvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-F num` | 仿真的时帧数 | 32 |
| `-W num` | 仿真使用的字数 | 8 |
| `-T num` | 近似运行时限（秒） | 30 |
| `-A file` | 包含用户仿真向量的文本文件名 | random simulation |
| `-L file` | 日志文件名 | no logging |
| `-n` | 切换新旧实现 | old |
| `-m` | 切换比较电路（miter）与一般电路模式 | miter |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

记录模式数、随机种子和帧数。有限样本中没有观察到差异，仍需正式验证。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L95) · [`Abc_CommandSim`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L370)

处理函数中出现的符号 · [`Abc_NtkDarSeqSim`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L383) · [`Abc_NtkWriteLogFile`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L483)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`cec`](cec.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
