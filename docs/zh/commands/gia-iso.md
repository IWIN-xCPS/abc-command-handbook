# `&iso`

[English](../../en/commands/gia-iso.md)

比较多个输出背后的时序依赖锥，为每组同构输出保留代表，并记录输出分组。

![时序输出锥 → 按同构关系分组 → 每组保留一个代表](../figures/gia-iso.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&iso -v
&ps
```

输出示例

```text
Reduced 3 outputs to 3 candidate   classes (0 outputs are in 0 non-trivial classes).  Time =     0.00 sec
Finished        0 outputs (out of        3)...Reduced 3 outputs to 3 equivalence classes (0 outputs are in 0 non-trivial classes).  Time =     0.00 sec
Nontrivial classes:
pilot    : i/o =     10/      3  and =      20  lev =    7 (   5.33)  mem = 0.00 MB
```

## 工作原理

非平凡类至少包含两个输出。本例把三个输出分成三类，因此 `Nontrivial classes` 后没有条目，也没有输出可合并。

时序验证从初始寄存器状态出发，沿转移关系检查坏输出。有限帧展开寻找短反例，归纳证明则需要覆盖后续所有步。

## 参数

```text
&iso [-neqdvwh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-n` | 切换新的快速算法 | 是 |
| `-e` | 切换计算等价类数量下界 | 否 |
| `-q` | 切换以额外运行时间换取更高质量 | 否 |
| `-d` | 切换将当前 AIG 视为双输出比较电路 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-w` | 切换更详细的输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

核对初始状态、约束和坏输出极性。在帧数上限内没有反例仍可能在后面失败。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L123) · [`Abc_CommandAbc9Iso`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L3342)

处理函数中出现的符号 · [`Gia_ManIsoReduce2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L3388) · [`Gia_ManIsoReduce`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L3390)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
