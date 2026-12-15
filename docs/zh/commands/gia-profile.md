# `&profile`

[English](../../en/commands/gia-profile.md)

统计与反图中常见的门结构。选择 NPN 分类时需要预先映射到最多三输入的 LUT。

![与反图逻辑 → 对门结构分类 → 统计结构出现频次](../figures/gia-profile.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&profile
```

输出示例

```text
Showing TFI/node/TFO structures that appear more than 0 times.
     0 :      8 : Weight =     7  First obj =    12 :     iPI   iAND         ->   AND  ->  1 x oAND
     1 :      4 : Weight =     4  First obj =     5 :                        ->    PI  ->  2 x oAND
…
    14 :     15 : Weight =     1  First obj =    26 :    iMUX                ->    PO  ->
    15 :     16 : Weight =     1  First obj =    27 :    iXOR                ->    PO  ->
```

## 工作原理

示例中 `First obj = 11` 所在行从左到右读作两个主输入驱动一个与门，该门再驱动三个与门。`First obj` 给出该类的一个代表编号。

输入输出、逻辑节点和层数描述不同维度。先确认电路表示，再选择要比较的字段。

## 参数

```text
&profile [-N num] [-nmavh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-N num` | 显示的类别大小限制 | 0 |
| `-n` | 切换统计 NPN 等价类（适用于映射到 3 输入 LUT 的 AIG） | 否 |
| `-m` | 切换统计多路器结构 | 否 |
| `-a` | 切换统计加法器结构 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

`and` 数与映射后的 `nd` 数口径不同。结构统计也无法证明功能等价。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L130) · [`Abc_CommandAbc9MuxProfile`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L2731)

处理函数中出现的符号 · [`Gia_ManMuxProfiling`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L2733) · [`Gia_ManProfileStructures`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L2734) · [`Acec_StatsCollect`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L2735) · [`Acec_ManProfile`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L2736) · [`Gia_ManHasMapping`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L2779)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`print_level`](print_level.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
