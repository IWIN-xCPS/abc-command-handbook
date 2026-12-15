# `&compare`

[English](../../en/commands/gia-compare.md)

对照两个 AIG 文件的结构相似性。默认报告用于定位结构差异，功能比较需另行开启。

![两个 AIG 文件 → 匹配图结构 → 查看结构差异 · 本例两次读取同一文件，两边均无独有节点。信号改名与拓扑改变需区分。](../figures/gia-compare.svg)

## 何时用

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md) → [`&write`](gia-write.md)

## 快速上手

```abc
read examples/lab/and2.blif
strash
&get
&write orig.aig
&compare orig.aig orig.aig
```

生成文件 · `orig.aig`

输出示例

```text
orig     : i/o =      2/      1  and =       1  lev =    1 (   1.00)  mem = 0.00 MB
orig     : i/o =      2/      1  and =       1  lev =    1 (   1.00)  mem = 0.00 MB
Printing 3 shared levels:
Level =   0. One =      0. Two =      0.  Common =      1.
Level =   1. One =      0. Two =      0.  Common =      1.
Level =   2. One =      0. Two =      0.  Common =      2.
```

## 工作原理

这里两侧都读取 `orig.aig`。分层报告中 `One` 和 `Two` 都为零，说明没有仅在某一侧出现的对象。

输入输出、逻辑节点和层数描述不同维度。先确认电路表示，再选择要比较的字段。

## 参数

```text
&compare <file1> <file2> [-fvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-f` | 切换是否比较功能 | 否 |
| `-v` | **不生效**。不改变输出的详细程度。 | — |
| `-h` | 显示命令用法 | — |

## 易错点

`and` 数与映射后的 `nd` 数口径不同。结构统计也无法证明功能等价。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L127) · [`Abc_CommandAbc9Compare`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L3619)

处理函数中出现的符号 · [`Gia_Iso4TestTwo`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L3621) · [`Gia_ManComparePrint`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L3622) · [`Gia_AigerRead`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L3650)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`print_level`](print_level.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [`&write`](gia-write.md) · [术语表](../glossary.md)
