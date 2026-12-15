# `&times`

[English](../../en/commands/gia-times.md)

复制设计形成多个并行实例。检查端口和节点数量随复制份数的变化。

![单份设计 → 建立 N 个并行副本 → 重新统计端口与节点 · 两份电路的输入相互独立。复制与门使数量翻倍，但深度仍为一。](../figures/gia-times.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/lab/and2.blif
strash
&get
&times -N 2
&ps
```

输出示例

```text
and2     : i/o =      4/      2  and =       2  lev =    1 (   1.00)  mem = 0.00 MB
```

## 工作原理

对两输入与门复制两份，本例得到四个输入、两个输出、两个与节点，深度仍为 1。

生成器用尺寸或结构参数构造测试对象。固定输入参数有助于把后续算法的差异与样本变化分开。

## 参数

```text
&times [-N <num>] [-vh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-N num` | 创建的副本数量 | 2 |
| `-v` | **不生效**。不改变输出的详细程度。 | — |
| `-h` | 显示命令用法 | — |

## 易错点

先用小规模参数，确认输出是内存对象还是磁盘文件，并检查覆盖风险。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L161) · [`Abc_CommandAbc9Times`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L4208)

处理函数中出现的符号 · [`Gia_ManDupTimes`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L4242)

[`read`](read.md) · [`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
