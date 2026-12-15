# `&add1hot`

[English](../../en/commands/gia-add1hot.md)

把独热约束追加为输出。时序电路约束寄存器，组合电路改为约束主输入。

![寄存器或主输入 → 编码独热条件 → 追加约束输出 · 两个信号的与门排除 11，或非门排除 00。合法赋值让两个约束输出都为零。](../figures/gia-add1hot.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/flows/bug.blif
strash
&get
&add1hot
&ps
```

输出示例

```text
pipeline : i/o =      1/      3(c=2)  ff =      2  and =       2  lev =    1 (   0.60)  mem = 0.01 MB
```

## 工作原理

示例的 `i/o = 1/3(c=2)` 表示三个输出中有两个约束，原来的性质输出仍只有一个。

时序验证从初始寄存器状态出发，沿转移关系检查坏输出。有限帧展开寻找短反例，归纳证明则需要覆盖后续所有步。

## 参数

```text
&add1hot [-vh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-v` | **不生效**。不改变输出的详细程度。 | — |
| `-h` | 显示命令用法 | — |

## 易错点

核对初始状态、约束和坏输出极性。在帧数上限内没有反例仍可能在后面失败。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L129) · [`Abc_CommandAbc9Add1Hot`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L3538)

处理函数中出现的符号 · [`Gia_ManDupOneHot`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L3561)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
