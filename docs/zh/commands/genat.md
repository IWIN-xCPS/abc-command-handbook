# `genat`

[English](../../en/commands/genat.md)

按各列的位数生成加法树，写入 `out.blif` 并读回当前网络。

![按权重分配输入位 → 计算可能的最大和 → 选用四位输出 · genat 3 2 1 的六个输入权重为 1、1、1、2、2、4，最大和为 11，超过三位能表示的上限 7。](../figures/genat.svg)

## 何时用

已知每一位上有多少个数需要相加时，用它生成相应的加法树。

## 快速上手

```abc
genat 3 2 1
print_stats
```

生成文件 · `out.blif`

输出示例

```text
Created 4-bit 6-input AT with 2 FAs and 1 HAs.
Hierarchy reader flattened 3 instances of logic boxes and left 0 black boxes.
AT6_4                         : i/o =    6/    4  lat =    0  nd =    21  edge =     38  cube =    21  lev = 9
```

## 工作原理

列高 `3 2 1` 对应 6 个输入，最大和为 `3×1 + 2×2 + 1×4 = 11`。日志的四位输出足以表示它。

生成器用尺寸或结构参数构造测试对象。固定输入参数有助于把后续算法的差异与样本变化分开。

## 参数

```text
genat [-dvh] <n1> <n2> ... <nn>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-d` | 切换是否建立双树结构 | 否 |
| `-v` | **不生效**。不改变输出的详细程度。 | — |
| `-h` | 显示命令用法 | — |

## 易错点

先用小规模参数，确认输出是内存对象还是磁盘文件，并检查覆盖风险。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L74) · [`Abc_CommandGenAT`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L759)

处理函数中出现的符号 · [`Abc_GenAT`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L761) · [`Abc_GenATDual`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L762) · [`Cmd_CommandExecute`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L793)

[`read`](read.md) · [`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [术语表](../glossary.md)
