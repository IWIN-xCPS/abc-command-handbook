# `&pfan`

[English](../../en/commands/gia-pfan.md)

查看节点扇入、扇出分布，并列出指定数量的高扇出节点以定位集中共享的信号。

![图节点 → 统计扇入与扇出 → 列出高扇出信号](../figures/gia-pfan.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&pfan -N 3
```

输出示例

```text
The distribution of fanins, fanouts. and MFFCs in the network:
         Number    Nodes with fanin   Nodes with fanout   Nodes with MFFC
              1 :                             18                   1
…
     11 : i/o/c = 2     3     0  l =   1  s =    2  TFI =      1  TFO =     13  C0 =     8  C1 =     5
Memory for logic network =     0.001 MB  Time =     0.00 sec
```

## 工作原理

节点 11 的 `i/o/c` 前两项是 2 和 3，分别表示直接扇入和扇出。`TFO = 13` 还会沿扇出继续追踪到更远的节点。

输入输出、逻辑节点和层数描述不同维度。先确认电路表示，再选择要比较的字段。

## 参数

```text
&pfan [-N num] [-h]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-N num` | 要检查的高扇出节点数 | 0 |
| `-h` | 显示命令用法 | — |

## 易错点

`and` 数与映射后的 `nd` 数口径不同。结构统计也无法证明功能等价。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L126) · [`Abc_CommandAbc9PFan`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L2537)

处理函数中出现的符号 · [`Gia_ManPrintFanio`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L2568)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`print_level`](print_level.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
