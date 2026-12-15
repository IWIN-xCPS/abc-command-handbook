# `dprove`

[English](../../en/commands/dprove.md)

在已有时序 miter 上尝试证明坏输出不可达，可结合多种时序化简和验证过程。

![时序比较电路 → 化简并尝试验证 → 查看最终证明状态](../figures/dprove.svg)

## 何时用

本例在普通工作区的与反相图（AIG）上操作。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md)

## 快速上手

```abc
read examples/flows/safe.blif
strash
dprove -T 3
```

输出示例

```text
No output failed in 19 frames.  Time =     0.00 sec
Reached limit on the number of timeframes (20).
Networks are equivalent.  Time =     0.00 sec
```

## 工作原理

本例先显示某阶段达到 20 帧上限，最后仍报告等价。应区分单个子过程的停止原因和整个验证流程的结论。

时序验证从初始寄存器状态出发，沿转移关系检查坏输出。有限帧展开寻找短反例，归纳证明则需要覆盖后续所有步。

## 参数

```text
dprove [-AEFCGDVBRT num] [-L file] [-cbarmfijoupvwh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-c` | 切换是否在时序等价检查前先做组合等价检查 | 是 |
| `-b` | 切换是否在时序等价检查前先做 BMC | 是 |
| `-A num` | 有界模型检查（BMC）的深度上限 | 20 |
| `-E num` | BMC 阶段的冲突次数上限 | 2000 |
| `-F num` | 归纳深度上限 | 4 |
| `-C num` | 归纳时每个节点的冲突次数上限 | 1000 |
| `-G num` | 归纳阶段的全局冲突次数上限 | 5000000 |
| `-D num` | 插值阶段的冲突次数上限 | 10000 |
| `-V num` | 基于 BDD 的可达性分析所允许的寄存器数上限 | 150 |
| `-B num` | 基于 BDD 的可达性分析所允许的 BDD 规模上限 | 50000 |
| `-R num` | 可达性分析的迭代次数上限 | 1000000 |
| `-T num` | 性质导向可达性分析（PDR）的超时时间 | 60 |
| `-L file` | 日志文件名 | no logging |
| `-a` | 切换相位抽象 | 否 |
| `-r` | 切换是否在开始时做前向重定时 | 是 |
| `-m` | 切换是否执行以寄存器数最少为目标的重定时 | 是 |
| `-f` | 切换是否在内部使用 FRAIG 化简 | 是 |
| `-i` | 切换是否使用归纳法 | 是 |
| `-j` | 切换是否使用插值法 | 是 |
| `-k` | 切换是否对每个输出分别应用插值法 | 否 |
| `-o` | 切换是否在像计算期间重排 BDD 变量 | 是 |
| `-u` | 切换是否读回化简后仍未解决的时序差异电路 | 否 |
| `-p` | 切换是否在最后尝试性质导向的可达性分析 | 是 |
| `-w` | 切换额外的详细输出 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

核对初始状态、约束和坏输出极性。在帧数上限内没有反例仍可能在后面失败。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L110) · [`Abc_CommandDProve`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L537)

处理函数中出现的符号 · [`Fra_SecSetDefaultParams`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L546) · [`Abc_NtkDarProve`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L547) · [`Abc_NtkWriteLogFile`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L741) · [`Io_Read`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L748)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
