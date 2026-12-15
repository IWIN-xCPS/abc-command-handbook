# `&pipe`

[English](../../en/commands/gia-pipe.md)

向组合图插入流水寄存器，限制寄存器间的与反图层数。输出会增加周期延迟。

![组合逻辑 → 按深度插入流水寄存器 → 增加输出延迟周期](../figures/gia-pipe.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&pipe -D 4
&ps
```

输出示例

```text
pilot    : i/o =     10/      3  ff =      7  and =      20  lev =    4 (   2.00)  mem = 0.00 MB
```

## 工作原理

示例中 `-D 4` 将最长组合段压到 4 层，`ff = 7` 统计新增的寄存器位数。多条并行信号可在同一拍寄存，不能由 7 推出延迟七拍。

寄存器输出提供当前状态，寄存器输入定义下一状态。组合部分相同的两个网络仍可能因初值而产生不同轨迹。

## 参数

```text
&pipe [-D num] [-vh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-D num` | 触发器之间的最大 AIG 层数 | 20 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

区分主端口和寄存器边界，保留状态对应关系，并按时序语义复核变换。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L144) · [`Abc_CommandAbc9Pipeline`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L4928)

处理函数中出现的符号 · [`Gia_ManDupPipeline`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L4930) · [`Gia_ManLevelNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L4977)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
