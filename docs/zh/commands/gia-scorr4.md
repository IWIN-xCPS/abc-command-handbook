# `&scorr4`

[English](../../en/commands/gia-scorr4.md)

用第四套引擎计算时序对应关系。比较第三套实现时需对齐冲突预算，两者默认值不同。

![时序候选关系 → 引擎四按冲突上限检查 → 与引擎三的结果对照](../figures/gia-scorr4.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/flows/safe.blif
strash
&get
&scorr4
&ps
```

输出示例

```text
interlock : i/o =      1/      1  and =       0  lev =    0 (   0.00)  mem = 0.00 MB
```

## 工作原理

按节点设置冲突预算，`-C 0` 取消该上限。预算耗尽的候选关系仍需验证。

时序验证从初始寄存器状态出发，沿转移关系检查坏输出。有限帧展开寻找短反例，归纳证明则需要覆盖后续所有步。

## 参数

```text
&scorr4 [-FCS num] [-rkvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-F num` | 归纳步骤的时间帧数，至少为 1 | 1 |
| `-C num` | 单个节点的冲突数上限，0 表示不限 | 1000 |
| `-S num` | 每次查询的归纳辅助约束上限，0 表示无，-1 表示全部 | 4 |
| `-r` | 切换保持层数的 &drw 预处理 | 否 |
| `-k` | 切换 Kissat 基例和归纳步复核，并对可选重写做组合等价检查 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

核对初始状态、约束和坏输出极性。在帧数上限内没有反例仍可能在后面失败。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L139) · [`Abc_CommandAbc9Scorr4`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L4632)

处理函数中出现的符号 · [`Cec_ManLSCorrespondence4`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L4634) · [`Cec_ManCorSetDefaultParams`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L4638) · [`Gia_ManRegBoxNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L4670)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
