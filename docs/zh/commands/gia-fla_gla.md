# `&fla_gla`

[English](../../en/commands/gia-fla_gla.md)

把保留寄存器的范围展开为门级抽象表。转换后原寄存器表被释放。

![已保留的寄存器 → 展开到门级边界 → 用门级表取代寄存器表](../figures/gia-fla_gla.svg)

## 何时用

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md) → [`&abs_create`](gia-abs_create.md)

## 快速上手

```abc
read examples/flows/bug.blif
strash
&get
&abs_create 0
&fla_gla
&gla_derive
&ps
```

输出示例

```text
pipeline : i/o =      2/      1  ff =      1  and =       1  lev =    1 (   0.50)  mem = 0.00 MB
```

## 工作原理

若遇到缺少门级抽象的提示，先查寄存器表。该分支实际检查 `vFlopClasses`，可先运行 `&abs_create`。

把部分内部信号当成自由输入，会放宽可走的状态转移。精化把反例相关的逻辑重新放回模型。

## 参数

```text
&fla_gla [-vh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-v` | **不生效**。不改变输出的详细程度。 | — |
| `-h` | 显示命令用法 | — |

## 易错点

先在原模型上重放抽象反例。若轨迹不可复现，找出被抽掉的相关约束再精化。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L110) · [`Abc_CommandAbc9Fla2Gla`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L2553)

处理函数中出现的符号 · [`Gia_FlaConvertToGla`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L2581)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`pdr`](pdr.md) · [`read`](read.md) · [`strash`](strash.md) · [`&abs_create`](gia-abs_create.md) · [术语表](../glossary.md)
