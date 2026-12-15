# `&putontop`

[English](../../en/commands/gia-putontop.md)

把多份 AIG 按层串接成一张图，先确保相邻层的输出和输入接口可以对应。

![排好顺序的 AIG 文件 → 输出连接下一级输入 → 合成一张串接图](../figures/gia-putontop.svg)

## 何时用

把前一级电路的输出接到下一级输入，组成一个更大的测试电路。

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
&putontop stage1.aig stage2.aig
```

## 工作原理

下一层需要的输入多了就补外部输入，少了就把多余信号引到输出。程序按位置衔接，端口同名并不能保证接到一起。

生成器用尺寸或结构参数构造测试对象。固定输入参数有助于把后续算法的差异与样本变化分开。

## 参数

```text
&putontop [-vh] <file[1]> <file[2]> ... <file[N]>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-v` | **不生效**。不改变输出的详细程度。 | — |
| `-h` | 显示命令用法 | — |

## 易错点

先用小规模参数，确认输出是内存对象还是磁盘文件，并检查覆盖风险。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L169) · [`Abc_CommandAbc9PutOnTop`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L4926)

处理函数中出现的符号 · [`Gia_GenPutOnTop`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L4928)

[`read`](read.md) · [`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [术语表](../glossary.md)
