# `&esop`

[English](../../en/commands/gia-esop.md)

将输出表示成若干乘积项的异或，便于检查奇偶校验类逻辑的表达方式。

![重复的乘积项 → 两项异或相消 → 仅剩一项 · 异或使重复的乘积项相消。若换成普通或运算，仍会保留一项 ab。](../figures/gia-esop.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&esop
&ps
```

输出示例

```text
pilot    : i/o =     10/      3  and =      34  lev =    8 (   6.67)  mem = 0.00 MB
```

## 工作原理

同一项异或两次会相消，例如 `ab ⊕ ab ⊕ c = c`。试例重建后有 34 个 AND，紧凑的异或表达式未必也有很小的 AIG。

GIA 将与图按对象编号紧凑保存，供多数 `&` 命令使用。普通网络与 GIA 各有自己的当前对象。

## 参数

```text
&esop [-vh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-v` | 切换详细信息输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

在 GIA 中用 `&ps` 观察变化。要继续用普通网络命令，先确认是否需要 `&put` 取回结果。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L168) · [`Abc_CommandAbc9Esop`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L4981)

处理函数中出现的符号 · [`Eso_ManCompute`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L4983)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
