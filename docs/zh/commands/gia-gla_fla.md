# `&gla_fla`

[English](../../en/commands/gia-gla_fla.md)

把门级抽象转成寄存器级选择，以便按整个位的状态边界重建模型。

![门级抽象 → 识别需保留的状态位 → 用寄存器表取代门级表](../figures/gia-gla_fla.svg)

## 何时用

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md) → [`&abs_create`](gia-abs_create.md) → [`&fla_gla`](gia-fla_gla.md)

## 快速上手

```abc
read examples/flows/safe.blif
strash
&get
&abs_create 0
&fla_gla
&gla_fla
&abs_derive
&ps
```

输出示例

```text
interlock : i/o =      2/      1  ff =      1  and =       2  lev =    1 (   1.00)  mem = 0.00 MB
```

## 工作原理

转换会释放旧门表。下一步用 `&abs_derive` 按寄存器表建图，继续用 `&gla_derive` 则缺少所需的门表。

把部分内部信号当成自由输入，会放宽可走的状态转移。精化把反例相关的逻辑重新放回模型。

## 参数

```text
&gla_fla [-vh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-v` | **不生效**。不改变输出的详细程度。 | — |
| `-h` | 显示命令用法 | — |

## 易错点

先在原模型上重放抽象反例。若轨迹不可复现，找出被抽掉的相关约束再精化。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L111) · [`Abc_CommandAbc9Gla2Fla`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L2604)

处理函数中出现的符号 · [`Gia_GlaConvertToFla`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L2632)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`pdr`](pdr.md) · [`read`](read.md) · [`strash`](strash.md) · [`&abs_create`](gia-abs_create.md) · [`&fla_gla`](gia-fla_gla.md) · [术语表](../glossary.md)
