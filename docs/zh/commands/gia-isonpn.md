# `&isonpn`

[English](../../en/commands/gia-isonpn.md)

按输入取反、重排和输出取反下的函数同构关系归并组合输出。分组时允许极性变化。

![输出函数 → 置换输入并调整极性 → 允许输出取反后分组 · 反相两个输入和输出后，与变成或。两者是在允许极性变换时才等价。](../figures/gia-isonpn.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&isonpn -v
&ps
```

输出示例

```text
Nontrivial classes:
pilot    : i/o =     10/      3  and =      20  lev =    7 (   5.33)  mem = 0.00 MB
```

## 工作原理

例如二输入 AND 与 OR 可通过同时反相两个输入和输出相互转换。这种分组允许变换信号，不能据此把原来的两个输出直接短接。

组合等价验证把对应输出的差异组成一个查询。能使差异为真的输入就是反例。

## 参数

```text
&isonpn [-vh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

核对端口对应关系。达到资源上限时只能保留未决结论。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L124) · [`Abc_CommandAbc9IsoNpn`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L3428)

处理函数中出现的符号 · [`Gia_ManIsoNpnReduce`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L3430)

[`cec`](cec.md) · [`miter`](miter.md) · [`sat`](sat.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
