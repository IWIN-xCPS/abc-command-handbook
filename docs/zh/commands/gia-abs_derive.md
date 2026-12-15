# `&abs_derive`

[English](../../en/commands/gia-abs_derive.md)

按已有的寄存器表生成抽象电路。未保留的状态位可作为自由输入，使模型容许更多行为。

![两个状态位 → 仅保留编号 1 的寄存器 → 一个状态位加一个自由输入 · 寄存器 0 被替换为自由输入后，抽象图允许更多行为，因此抽象反例可能是伪反例。](../figures/gia-abs_derive.svg)

## 何时用

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md) → [`&abs_create`](gia-abs_create.md)

## 快速上手

```abc
read examples/flows/bug.blif
strash
&get
&abs_create 1
&abs_derive
&ps
```

输出示例

```text
pipeline : i/o =      2/      1  ff =      1  and =       1  lev =    1 (   0.50)  mem = 0.00 MB
```

## 工作原理

保留第 1 号寄存器后，`ff` 从 2 降到 1，`i/o` 变成 `2/1`。新增输入代替了另一位状态。

把部分内部信号当成自由输入，会放宽可走的状态转移。精化把反例相关的逻辑重新放回模型。

## 参数

```text
&abs_derive [-vh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-v` | **不生效**。不改变输出的详细程度。 | — |
| `-h` | 显示命令用法 | — |

## 易错点

先在原模型上重放抽象反例。若轨迹不可复现，找出被抽掉的相关约束再精化。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L101) · [`Abc_CommandAbc9AbsDerive`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L1449)

处理函数中出现的符号 · [`Gia_ManDupAbsFlops`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L1482)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`pdr`](pdr.md) · [`read`](read.md) · [`strash`](strash.md) · [`&abs_create`](gia-abs_create.md) · [术语表](../glossary.md)
