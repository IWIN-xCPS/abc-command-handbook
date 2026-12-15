# `&scorr3`

[English](../../en/commands/gia-scorr3.md)

直接调用第三套时序对应实现。通过归纳帧数和节点冲突上限控制验证开销。

![跨时帧的逻辑 → 引擎三按帧数预算检查 → 已证对应关系](../figures/gia-scorr3.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/flows/safe.blif
strash
&get
&scorr3
&ps
```

输出示例

```text
interlock : i/o =      1/      1  and =       0  lev =    0 (   0.00)  mem = 0.00 MB
```

## 工作原理

先通过模拟找出可能始终相等的信号，再用归纳查询判断哪些关系可安全保留。

时序验证从初始寄存器状态出发，沿转移关系检查坏输出。有限帧展开寻找短反例，归纳证明则需要覆盖后续所有步。

## 参数

```text
&scorr3 [-FC num] [-kvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-F num` | 归纳步骤的时间帧数，至少为 1 | 1 |
| `-C num` | 每个节点的最大冲突次数 | 100 |
| `-k` | 切换用 Kissat 复核最终归纳基例和归纳步 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

核对初始状态、约束和坏输出极性。在帧数上限内没有反例仍可能在后面失败。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L138) · [`Abc_CommandAbc9Scorr3`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L4572)

处理函数中出现的符号 · [`Cec_ManLSCorrespondence3`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L4574) · [`Cec_ManCorSetDefaultParams`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L4578) · [`Gia_ManRegBoxNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L4605)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
