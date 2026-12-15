# `&gla_derive`

[English](../../en/commands/gia-gla_derive.md)

依据已有门级表生成抽象 GIA。可用 `&ps` 对照保留的逻辑和新增的自由输入。

![门级抽象表 → 替换省略的逻辑 → 带自由输入的抽象 GIA](../figures/gia-gla_derive.svg)

## 何时用

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md) → [`&abs_create`](gia-abs_create.md) → [`&fla_gla`](gia-fla_gla.md)

## 快速上手

```abc
read examples/flows/safe.blif
strash
&get
&abs_create 0
&fla_gla
&gla_derive
&ps
```

输出示例

```text
interlock : i/o =      2/      1  ff =      1  and =       2  lev =    1 (   1.00)  mem = 0.00 MB
```

## 工作原理

示例的互锁电路原有 3 个与节点和 2 个寄存器。抽象后 `and = 2`、`ff = 1`，可直接看出删去了哪些类型的对象。

把部分内部信号当成自由输入，会放宽可走的状态转移。精化把反例相关的逻辑重新放回模型。

## 参数

```text
&gla_derive [-vh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-v` | **不生效**。不改变输出的详细程度。 | — |
| `-h` | 显示命令用法 | — |

## 易错点

先在原模型上重放抽象反例。若轨迹不可复现，找出被抽掉的相关约束再精化。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L103) · [`Abc_CommandAbc9GlaDerive`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L1586)

处理函数中出现的符号 · [`Gia_ManDupAbsGates`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L1624)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`pdr`](pdr.md) · [`read`](read.md) · [`strash`](strash.md) · [`&abs_create`](gia-abs_create.md) · [`&fla_gla`](gia-fla_gla.md) · [术语表](../glossary.md)
