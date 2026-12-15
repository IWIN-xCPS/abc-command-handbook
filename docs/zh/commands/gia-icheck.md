# `&icheck`

[English](../../en/commands/gia-icheck.md)

用指定帧数做专用归纳检查，搜索足以支持归纳步骤的较小下一状态函数集合。

![有限帧转移关系 → 筛选下一状态函数 → 检查归纳步骤](../figures/gia-icheck.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/flows/safe.blif
strash
&get
&icheck -M 2 -T 2 -v
```

输出示例

```text
Solving M-inductiveness for design interlock with 3 AND nodes and 2 flip-flops with direct natural flop order:
I =    0 :  AIG =      12.  SAT vars =      48.  SAT conf =       9.  S =     2. (100.00 %)  Time =     0.00 secI =    1 :  AIG =      12.  SAT vars =      48.  SAT conf =      11.  S =…
I =    0 :  AIG =      18.  SAT vars =      67.  SAT conf =      14.  S =     1. ( 50.00 %)  Time =     0.00 secI =    1 :  AIG =      18.  SAT vars =      67.  SAT conf =      16.  S =…
```

## 工作原理

`-M 2` 涉及两帧的归纳检查。`-d` 可列出选中的集合，改变寄存器搜索顺序后可对照哪些下一状态函数仍会入选。

时序验证从初始寄存器状态出发，沿转移关系检查坏输出。有限帧展开寻找短反例，归纳证明则需要覆盖后续所有步。

## 参数

```text
&icheck [-MT num] [-esrbdvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-M num` | 归纳使用的时帧数 | 1 |
| `-T num` | 全局近似运行时限（秒） | 0 |
| `-e` | 切换是否使用空的下一状态函数集合 | 否 |
| `-s` | 切换是否搜索极小子集 | 是 |
| `-r` | 切换是否逆序搜索 | 否 |
| `-b` | 切换是否从主输出逆向搜索 | 否 |
| `-d` | 切换是否打印结果集合 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

核对初始状态、约束和坏输出极性。在帧数上限内没有反例仍可能在后面失败。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L147) · [`Abc_CommandAbc9ICheck`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L5319)

处理函数中出现的符号 · [`Bmc_PerformISearch`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L5385) · [`Bmc_PerformICheck`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L5387)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
