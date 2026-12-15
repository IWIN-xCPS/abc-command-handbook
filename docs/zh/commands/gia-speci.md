# `&speci`

[English](../../en/commands/gia-speci.md)

通过推测归约检查候选等价类。先运行 `&equiv -s`，让当前时序图带有候选关系。

![来自 &equiv -s 的候选 → 进行推测归约 → 检查假设的等价关系](../figures/gia-speci.svg)

## 何时用

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md) → [`&equiv`](gia-equiv.md)

## 快速上手

这个例子里没有足够的候选，搜索会提前结束。

```abc
read examples/flows/bug.blif
strash
&get
&equiv -s
&speci
```

输出示例

```text
Performing rounds of random simulation of 20 frames with 100 words.
Random simulation is stopped after 20 rounds.
pipeline : i/o =      1/      1  ff =      2  and =       1  lev =    1 (   0.33)  mem = 0.00 MB
cst =       0  cls =      0  lit =       0  unused =       4  proof =     0
Gia_CommandSpecI: No equivalences left.
```

## 工作原理

暂时以代表节点替代同类节点，生成检查这些关系的目标。本例的 `cls = 0` 和 `No equivalences left` 表明候选已耗尽，程序提前停止。要检查原设计的安全性，仍需运行验证命令。

时序验证从初始寄存器状态出发，沿转移关系检查坏输出。有限帧展开寻找短反例，归纳证明则需要覆盖后续所有步。

## 参数

```text
&speci [-FC num] [-fmvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-F num` | 最大时间帧数 | 100 |
| `-C num` | 每个节点的最大冲突次数 | 25000 |
| `-f` | 切换从较晚的帧开始有界模型检查 | 是 |
| `-m` | 切换比较电路（miter）与一般电路模式 | miter |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

核对初始状态、约束和坏输出极性。在帧数上限内没有反例仍可能在后面失败。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L124) · [`Abc_CommandAbc9SpecI`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L2146)

处理函数中出现的符号 · [`Gia_CommandSpecI`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L2148)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [`&equiv`](gia-equiv.md) · [术语表](../glossary.md)
