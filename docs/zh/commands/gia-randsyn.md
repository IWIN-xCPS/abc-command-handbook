# `&randsyn`

[English](../../en/commands/gia-randsyn.md)

按给定种子产生另一种综合结构。固定映射器和目标宽度再比较，便能观察结构选择对映射的影响。

![指定随机种子 → 改变综合结构 → 用同一映射器比较结果](../figures/gia-randsyn.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&randsyn -S 3
&ps
```

输出示例

```text
pilot    : i/o =     10/      3  and =      20  lev =    5 (   4.00)  mem = 0.00 MB
```

## 工作原理

示例的种子 3 使与图从 7 层降至 5 层，仍有 20 个与节点。换种子前重新载入原图，避免把上次重组的结果也带入比较。

GIA 将与图按对象编号紧凑保存，供多数 `&` 命令使用。普通网络与 GIA 各有自己的当前对象。

## 参数

```text
&randsyn [-S <num>] [-vh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-S <num>` | 用户指定的随机种子（0 ≤ num ≤ 100） | 0 |
| `-v` | **不生效**。不改变输出的详细程度。 | — |
| `-h` | 显示命令用法 | — |

## 易错点

在 GIA 中用 `&ps` 观察变化。要继续用普通网络命令，先确认是否需要 `&put` 取回结果。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L150) · [`Abc_CommandAbc9RandSyn`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L5069)

处理函数中出现的符号 · [`Gia_ManRandSyn`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L5071) · [`Abc_Random`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L5104)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
