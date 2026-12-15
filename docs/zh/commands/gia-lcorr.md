# `&lcorr`

[English](../../en/commands/gia-lcorr.md)

寻找在合法时序行为中保持等价的寄存器，先削减状态表示再做性质验证。

![合法轨迹上的寄存器 → 证明状态对应关系 → 缩减状态向量 · 复位值相等是归纳起点。若每个输入都能保持相等，两位就会在每一拍都相等。](../figures/gia-lcorr.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/flows/safe.blif
strash
&get
&lcorr
&ps
```

输出示例

```text
interlock : i/o =      1/      1  ff =      2  and =       3  lev =    1 (   1.00)  mem = 0.00 MB
```

## 工作原理

两位寄存器若初值相同，并且每次相等时下一拍仍相等，就能共用一位状态。示例的 `ff = 2` 表示结果仍保留两位。

时序验证从初始寄存器状态出发，沿转移关系检查坏输出。有限帧展开寻找短反例，归纳证明则需要覆盖后续所有步。

## 参数

```text
&lcorr [-FCPX num] [-rcvwh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-F num` | 归纳步骤的时间帧数 | 1 |
| `-C num` | 每个节点的最大冲突次数 | 100 |
| `-P num` | 前缀的时间帧数 | 0 |
| `-X num` | 改善很小或没有改善的迭代次数 | 0 |
| `-r` | 切换细化时使用的蕴含环 | 是 |
| `-c` | 切换是否使用基于电路的 SAT 求解器 | 是 |
| `-v` | 切换详细输出 | 否 |
| `-w` | 切换等价触发器的详细报告 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

核对初始状态、约束和坏输出极性。在帧数上限内没有反例仍可能在后面失败。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L135) · [`Abc_CommandAbc9Lcorr`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L4009)

处理函数中出现的符号 · [`Cec_ManCorSetDefaultParams`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L4014) · [`Gia_ManBoxNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L4086) · [`Gia_ManRegBoxNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L4086) · [`Gia_ManSweepWithBoxes`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L4093) · [`Cec_ManLSCorrespondence`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L4102)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
