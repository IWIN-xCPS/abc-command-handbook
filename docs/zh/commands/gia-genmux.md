# `&genmux`

[English](../../en/commands/gia-genmux.md)

用控制位数量或分组字符串指定多路器树。

![三级选择 → 分成两个四路组 → 从八路中选出一路 · 一个选择位让候选数减半。三个选择位即可从八路数据中选出一路。](../figures/gia-genmux.svg)

## 何时用

三个控制位能在八个数据输入中选择一个。

## 快速上手

```abc
&genmux -K 3
&ps
```

输出示例

```text
Generated a 8:1 MUX with the following groups: 111
mux      : i/o =     11/      1  and =      21  lev =    6 (   6.00)  mem = 0.00 MB
```

## 工作原理

`111` 依次使用三个单比特选择级。第一级把八路缩成四路，再缩成两路、一路，连同控制位共需 11 个输入。

生成器用尺寸或结构参数构造测试对象。固定输入参数有助于把后续算法的差异与样本变化分开。

## 参数

```text
&genmux [-K <num>] [-vh] <string>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-K num` | 控制输入数 | undefined |
| `-v` | **不生效**。不改变输出的详细程度。 | — |
| `-h` | 显示命令用法 | — |

## 易错点

先用小规模参数，确认输出是内存对象还是磁盘文件，并检查覆盖风险。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L91) · [`Abc_CommandAbc9GenMux`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L2308)

处理函数中出现的符号 · [`Gia_ManGenMux`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L2310) · [`Wlc_NtkMuxTreeString`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L2341)

[`read`](read.md) · [`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [术语表](../glossary.md)
