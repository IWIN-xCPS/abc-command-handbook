# `indcut`

[English](../../en/commands/indcut.md)

从局部割提取辅助性质以加强 k 步归纳，尝试排除妨碍证明的伪状态。

![局部割函数 → 补充辅助性质 → 排除伪状态](../figures/indcut.svg)

## 何时用

本例在普通工作区的与反相图（AIG）上操作。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md)

别名与简写 · `ic`

## 快速上手

```abc
read examples/flows/safe.blif
strash
indcut -F 2
```

输出示例

```text
*** BATCH 1:  Using 4-cuts.
Problem is inductive without strengthening.
```

## 工作原理

日志先提到四输入割，随后出现 `inductive without strengthening`。这表示原性质本身已满足归纳检查，无须附加割性质。

时序验证从初始寄存器状态出发，沿转移关系检查坏输出。有限帧展开寻找短反例，归纳证明则需要覆盖后续所有步。

## 参数

```text
indcut [-FPCMLNB num] [-sbrtvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-F num` | 归纳帧数，1 表示简单归纳 | 1 |
| `-P num` | 前缀的时间帧数，0 表示无前缀 | 0 |
| `-C num` | 用于加强归纳的子句数上限 | 5000 |
| `-M num` | 割大小 M，取值 2 至 12 | 4 |
| `-L num` | 计算割时考虑的逻辑层数上限 | 8 |
| `-N num` | 每个节点计算的割数上限 | 16 |
| `-B num` | 尝试的不变式批次数上限 | 1 |
| `-s` | 切换是否逐批增大割 | 否 |
| `-b` | 切换是否执行有界模型检查（BMC） | 是 |
| `-r` | 切换是否启用寄存器子句 | 是 |
| `-t` | 切换证明目标与计算无关项两种模式 | 是 |
| `-v` | 切换详细输出 | 否 |
| `-w` | 源码 · 切换更详细的诊断 | — |
| `-h` | 显示命令用法 | — |

## 易错点

核对初始状态、约束和坏输出极性。在帧数上限内没有反例仍可能在后面失败。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L117) · [`Abc_CommandIndcut`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L2144)

处理函数中出现的符号 · [`Abc_NtkDarClau`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L2161)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
