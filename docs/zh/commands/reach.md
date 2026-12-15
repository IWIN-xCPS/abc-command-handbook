# `reach`

[English](../../en/commands/reach.md)

用 BDD 表示状态集合并向前探索可达状态，检查能否到达时序 miter 的错误输出。

![用 BDD 表示初态集合 → 探索后继状态 → 检查差异输出能否触发](../figures/reach.svg)

## 何时用

本例在普通工作区的与反相图（AIG）上操作。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md)

## 快速上手

```abc
read examples/flows/safe.blif
strash
reach -T 3
```

输出示例

```text
The miter is proved unreachable after 1 iterations.  Time =     0.01 sec
```

## 工作原理

本例在一次迭代后证明错误不可达。可达状态包含 `00`、`10` 和 `01`，都不会让两个状态位同时为 1。

时序验证从初始寄存器状态出发，沿转移关系检查坏输出。有限帧展开寻找短反例，归纳证明则需要覆盖后续所有步。

## 参数

```text
reach [-TBF num] [-L file] [-proyvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-T num` | 近似时间上限，以秒计（0 表示不限） | 0 |
| `-B num` | 中间 BDD 的节点数上限 | 50000 |
| `-F num` | 可达性计算的最大迭代次数 | 1000 |
| `-L file` | 日志文件名 | no logging |
| `-p` | 启用分区像计算 | 是 |
| `-r` | 启用 BDD 变量动态重排 | 是 |
| `-o` | 切换是否在像计算期间重排 BDD 变量 | 是 |
| `-y` | 跳过性质输出检查 | 否 |
| `-v` | 打印详细信息 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

核对初始状态、约束和坏输出极性。在帧数上限内没有反例仍可能在后面失败。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L107) · [`Abc_CommandReach`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L166)

处理函数中出现的符号 · [`Abc_NtkDarReach`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L173) · [`Bbr_ManSetDefaultParams`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L176) · [`Abc_NtkWriteLogFile`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L269)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
