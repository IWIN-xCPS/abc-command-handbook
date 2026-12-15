# `&genadder`

[English](../../en/commands/gia-genadder.md)

指定操作数位宽生成加法器。

![操作数位宽 n → 两个 n 位操作数相加 → 加法器电路 · 两个八位操作数共占 16 个输入。不引出进位时，输出只保留和的低八位。](../figures/gia-genadder.svg)

## 何时用

默认逐位传播进位，切换前缀结构后可比较进位深度。

## 快速上手

```abc
&genadder -N 8
&ps
```

输出示例

```text
Generating 8-bit ripple-carry adder without carry-in and carry-out
adder    : i/o =     16/      8  and =      52  lev =   16 (   9.00)  mem = 0.00 MB
```

## 工作原理

默认 8 位版本的 `i/o = 16/8` 对应两个操作数和低 8 位的和，`-c` 才引入进位输入与输出。此处 `-h` 选择 Huan–Carlsson 结构。

生成器用尺寸或结构参数构造测试对象。固定输入参数有助于把后续算法的差异与样本变化分开。

## 参数

```text
&genadder [-N <num>] [-sbhmcv]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-N num` | 加法器位宽 | undefined |
| `-s` | 切换是否使用 Sklansky 加法器 | 否 |
| `-b` | 切换是否使用 Brent–Kung 加法器 | 否 |
| `-h` | 切换是否使用 Huan–Carlsson 加法器 | 否 |
| `-m` | 切换是否使用基于多数门的 M/M 加法器 | 否 |
| `-c` | 切换是否提供进位输入和进位输出 | 否 |
| `-v` | 切换详细信息输出 | 否 |

## 易错点

先用小规模参数，确认输出是内存对象还是磁盘文件，并检查覆盖风险。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L85) · [`Abc_CommandAbc9GenAdder`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L909)

处理函数中出现的符号 · [`Gia_ManGenAdder`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L911)

[`read`](read.md) · [`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [术语表](../glossary.md)
