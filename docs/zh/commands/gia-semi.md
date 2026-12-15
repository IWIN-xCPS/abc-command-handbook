# `&semi`

[English](../../en/commands/gia-semi.md)

用半形式化搜索细分当前的候选等价类。先用 `&equiv -s` 建立时序候选，再用反例排除错误配对。

![&equiv -s 的候选类 → 半形式化搜索区分轨迹 → 拆分已否定的配对](../figures/gia-semi.svg)

## 何时用

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md) → [`&equiv`](gia-equiv.md)

## 快速上手

这个例子里没有足够的候选，搜索会提前结束。

```abc
read examples/flows/bug.blif
strash
&get
&equiv -s
&semi -T 1
```

输出示例

```text
Performing rounds of random simulation of 20 frames with 100 words.
Random simulation is stopped after 20 rounds.
Cec_ManSeqSemiformal: There are only trivial equiv candidates left (PO drivers). Quitting.
```

## 工作原理

若同类节点在某一帧取值不同，就要拆分该类。小例子只剩驱动输出的平凡候选，出现 `only trivial equiv candidates left` 后会提前停止。此时没有证明整个电路的安全性。

时序验证从初始寄存器状态出发，沿转移关系检查坏输出。有限帧展开寻找短反例，归纳证明则需要覆盖后续所有步。

## 参数

```text
&semi [-WRFSMCT num] [-mdvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-W num` | 仿真使用的字数 | 31 |
| `-R num` | 仿真轮数上限 | 200 |
| `-F num` | 展开帧数上限 | 200 |
| `-S num` | 连续未能细化多少轮后停止 | 3 |
| `-M num` | 有界推测归约模型（SRM）的最少输出数 | 0 |
| `-C num` | 每个节点的最大冲突次数 | 100 |
| `-T num` | 近似运行时限（秒） | 0 |
| `-m` | 切换比较电路（miter）与一般电路模式 | circuit |
| `-d` | 切换是否用两个主输出代替异或 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

核对初始状态、约束和坏输出极性。在帧数上限内没有反例仍可能在后面失败。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L128) · [`Abc_CommandAbc9Semi`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L2658)

处理函数中出现的符号 · [`Cec_ManSmfSetDefaultParams`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L2662) · [`Abc_CommandAbc9Resim`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L2762) · [`Cec_ManSeqSemiformal`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L2765)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [`&equiv`](gia-equiv.md) · [术语表](../glossary.md)
