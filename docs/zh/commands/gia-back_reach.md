# `&back_reach`

[English](../../en/commands/gia-back_reach.md)

通过电路余因子反向搜索可能到达坏状态的前驱。要求单主输出图。

![坏状态 → 对转移逻辑求余因子 → 前驱状态](../figures/gia-back_reach.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/flows/safe.blif
strash
&get
&back_reach -F 4 -T 1
```

输出示例

```text
Backward reachability converged after 0 iterations.  Runtime =     0.00 sec
Property holds.
```

## 工作原理

求前驱时固定下一状态需要满足的条件，再检查哪些当前状态能产生它。`-F` 控制向前追溯的深度。

时序验证从初始寄存器状态出发，沿转移关系检查坏输出。有限帧展开寻找短反例，归纳证明则需要覆盖后续所有步。

## 参数

```text
&back_reach [-FCT <num>] [-vh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-F num` | 归纳深度上限 | 1000000 |
| `-C num` | 归纳时每个节点的冲突次数上限 | 1000000 |
| `-T num` | 性质导向可达性分析（PDR）的超时时间 | 10 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

核对初始状态、约束和坏输出极性。在帧数上限内没有反例仍可能在后面失败。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L121) · [`Abc_CommandAbc9BackReach`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L3255)

处理函数中出现的符号 · [`Gia_ManCofTest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L3257)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
