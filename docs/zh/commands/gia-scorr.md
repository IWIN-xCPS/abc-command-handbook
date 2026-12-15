# `&scorr`

[English](../../en/commands/gia-scorr.md)

通过时序信号对应关系识别可合并节点。比较时使用相同的初态假设和归纳深度。

![相同初态假设 → 用归纳法检查信号 → 合并已证对应的节点](../figures/gia-scorr.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/flows/safe.blif
strash
&get
&scorr
&ps
```

输出示例

```text
interlock : i/o =      1/      1  and =       0  lev =    0 (   0.00)  mem = 0.00 MB
```

## 工作原理

示例的两个状态位互斥，坏输出始终为零。化简后没有与节点，仍保留一个输出端口。

时序验证从初始寄存器状态出发，沿转移关系检查坏输出。有限帧展开寻找短反例，归纳证明则需要覆盖后续所有步。

## 参数

```text
&scorr [-FCGXPSZ num] [-pkrecqowvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-F num` | 归纳步骤的时间帧数 | 1 |
| `-C num` | 每个节点的最大冲突次数 | 100 |
| `-G num` | 前缀的时间帧数 | 0 |
| `-X num` | 改善很小或没有改善的迭代次数 | 0 |
| `-P num` | 并发进程数 | 1 |
| `-S num` | 每个分区中的触发器数 | 0 |
| `-Z num` | 每个触发器被纳入分区的平均次数 | 0 |
| `-p` | 切换对输入 AIG 进行划分 | 否 |
| `-k` | 切换使用常量对应关系 | 否 |
| `-r` | 切换细化时使用的蕴含环 | 是 |
| `-e` | 切换是否把等价实现保留为结构选择 | 否 |
| `-c` | 切换是否使用基于电路的 SAT 求解器 | 是 |
| `-q` | 切换是否在主输出不再是常量候选时退出 | 否 |
| `-o` | 切换调用旧引擎 | 否 |
| `-w` | 切换等价触发器的详细报告 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

核对初始状态、约束和坏输出极性。在帧数上限内没有反例仍可能在后面失败。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L136) · [`Abc_CommandAbc9Scorr`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L4132)

处理函数中出现的符号 · [`Cec_ManScorrCorrespondence`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L4134) · [`Gia_ManScorrDivideTest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L4135) · [`Gia_SignalCorrespondencePart`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L4136) · [`Cec_ManCorSetDefaultParams`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L4142) · [`Gia_ManBoxNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L4262)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
