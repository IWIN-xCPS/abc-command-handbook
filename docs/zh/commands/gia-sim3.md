# `&sim3`

[English](../../en/commands/gia-sim3.md)

采用稀有状态导向的时序模拟，优先探索普通随机向量不容易覆盖的寄存器组合。

![偏向罕见状态 → 到达 QR = 10 → 第 2 帧触发 bad · 罕见状态仿真在 bug.blif 中发现失败帧。连续两拍输入 1 即可复现。](../figures/gia-sim3.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/flows/bug.blif
strash
&get
&sim3 -F 4
```

输出示例

```text
Output 0 of miter "pipeline" was asserted in frame 2.  Time =     0.00 sec
```

## 工作原理

本例在第 2 帧命中坏输出。结合初态 00 检查连续两个高电平如何进入两个寄存器。

仿真把输入模式通过逻辑传播并采样输出。按位并行可在一次机器字运算中处理多个模式。

## 参数

```text
&sim3 [-FWBRNT num] [-gvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-F num` | 仿真的时帧数 | 20 |
| `-W num` | 仿真使用的字数 | 50 |
| `-B num` | 每个分组的触发器数量 | 8 |
| `-R num` | 仿真轮数 | 0 |
| `-S num` | 重启前的轮数 | 0 |
| `-N num` | 随机种子（1 ≤ num ≤ 1000） | 0 |
| `-T num` | 近似运行时限（秒） | 0 |
| `-G num` | 源码 · 设置超时间隔 `TimeOutGap` | — |
| `-g` | 切换启发式触发器分组 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

记录模式数、随机种子和帧数。有限样本中没有观察到差异，仍需正式验证。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L105) · [`Abc_CommandAbc9Sim3`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L1571)

处理函数中出现的符号 · [`Ssw_RarSimulateGia`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L1573) · [`Ssw_RarSetDefaultParams`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L1576)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`cec`](cec.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
