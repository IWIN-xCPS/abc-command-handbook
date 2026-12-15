# `&cof`

[English](../../en/commands/gia-cof.md)

把指定输入固定为常量，观察剩余变量上的子函数。输入序号从零开始。

![从 a ∧ b 开始 → -V 0 -C 1 固定 a 为 1 → 只剩下 b · 示例把编号 0 的输入 a 固定为 1，因此 a ∧ b 只剩 b。若将 a 固定为 0，结果就恒为 0。](../figures/gia-cof.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&cof -V 0 -C 1
&ps
```

输出示例

```text
Warning: Computing cofactor of var 0 with value 1.
pilot    : i/o =     10/      3  and =      19  lev =    6 (   4.67)  mem = 0.00 MB
```

## 工作原理

示例把第 0 个输入固定为 1，所以原来的 `a ∧ b` 可以简化为 `b`。图中 AND 数从 20 降为 19。

GIA 将与图按对象编号紧凑保存，供多数 `&` 命令使用。普通网络与 GIA 各有自己的当前对象。

## 参数

```text
&cof [-VCLN num] [-vh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-V num` | 求余因子的变量编号，从 0 开始 | 0 |
| `-C num` | 把一个变量固定为指定常量（0 或 1）以求余因子 | unused |
| `-L num` | 对扇出数超过此值的变量求余因子 | 0 |
| `-N num` | 对末尾指定数量的输入变量求余因子 | 0 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

在 GIA 中用 `&ps` 观察变化。要继续用普通网络命令，先确认是否需要 `&put` 取回结果。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L157) · [`Abc_CommandAbc9Cof`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L3808)

处理函数中出现的符号 · [`Gia_ManComputeCofs`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L3810) · [`Gia_ManDupCofactorVar`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L3880) · [`Gia_ManDupCofAll`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L3892) · [`Gia_ManDupCof`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L3898)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
