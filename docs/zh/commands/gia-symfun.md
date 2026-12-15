# `&symfun`

[English](../../en/commands/gia-symfun.md)

根据输入中 1 的个数生成对称函数。

![重排三个输入位 → 两组都有两个 1 → 多数函数输出 1 · 三输入多数函数只看 1 的个数。交换各位的位置不改变结果。](../figures/gia-symfun.svg)

## 何时用

三输入多数门在至少两个输入为 1 时置位。

## 快速上手

```abc
&symfun -M 3
&ps
```

输出示例

```text
sym      : i/o =      3/      1  and =       6  lev =    4 (   4.00)  mem = 0.00 MB
```

## 工作原理

三输入共有四种汉明重量。多数函数只在重量为 2 或 3 时为真。

生成器用尺寸或结构参数构造测试对象。固定输入参数有助于把后续算法的差异与样本变化分开。

## 参数

```text
&symfun [-MHXW num] [-vh] <str0> <str1> ... <str(N-1)>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-M <num>` | 按指定输入数生成多数门 | unused |
| `-H <num>` | 按指定输入数生成恰有一位为 1 的条件 | unused |
| `-X <num>` | 按指定输入数生成异或门 | unused |
| `-W <num>` | 按指定输入数生成权重函数 W | unused |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

先用小规模参数，确认输出是内存对象还是磁盘文件，并检查覆盖风险。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L84) · [`Abc_CommandAbc9SymFun`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L1639)

处理函数中出现的符号 · [`Gia_ManGenSymFun`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L1641) · [`Abc_Tt6Mask`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L1693) · [`Abc_Base2Log`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L1706) · [`Abc_TtReadBin64`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L1725)

[`read`](read.md) · [`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [术语表](../glossary.md)
