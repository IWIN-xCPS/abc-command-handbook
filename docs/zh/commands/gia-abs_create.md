# `&abs_create`

[English](../../en/commands/gia-abs_create.md)

按从零开始的寄存器编号创建保留表。用逗号分隔多个编号，再用 `&abs_derive` 查看实际模型。

![从零开始的寄存器编号 → 标记选中的编号 → 保留表供 &abs_derive 使用](../figures/gia-abs_create.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/flows/bug.blif
strash
&get
&abs_create 0
&abs_derive
&ps
```

输出示例

```text
pipeline : i/o =      2/      1  ff =      1  and =       1  lev =    1 (   0.50)  mem = 0.00 MB
```

## 工作原理

指定 `0` 保留第一个寄存器。创建后若再次执行，已有的表会阻止覆盖。

把部分内部信号当成自由输入，会放宽可走的状态转移。精化把反例相关的逻辑重新放回模型。

## 参数

```text
&abs_create [-vh] <comma-separated_list_of_zero-based_flop_ids>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-v` | **不生效**。不改变输出的详细程度。 | — |
| `-h` | 显示命令用法 | — |

## 易错点

先在原模型上重放抽象反例。若轨迹不可复现，找出被抽掉的相关约束再精化。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L100) · [`Abc_CommandAbc9AbsCreate`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L1377)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`pdr`](pdr.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
