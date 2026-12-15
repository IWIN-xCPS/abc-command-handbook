# `&regio`

[English](../../en/commands/gia-regio.md)

默认在主输入和主输出边界都加寄存器，内部结构保留。验证前应考虑新增周期。

![输入端寄存器 → 保留原有内部逻辑 → 输出端寄存器 · 十个输入和三个输出各加一级寄存器，共需十三个状态位。内部的 20 个与节点保留。](../figures/gia-regio.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&regio
&ps
```

输出示例

```text
pilot    : i/o =     10/      3  ff =     13  and =      20  lev =    7 (   1.00)  mem = 0.00 MB
```

## 工作原理

示例有 10 个主输入和 3 个主输出，两侧各加一层寄存器得到 `ff = 13`。内部仍有 20 个与节点，最长组合段仍是 7 层。

寄存器输出提供当前状态，寄存器输入定义下一状态。组合部分相同的两个网络仍可能因初值而产生不同轨迹。

## 参数

```text
&regio [-iovh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-i` | 切换在主输入端增加触发器 | 是 |
| `-o` | 切换在主输出端增加触发器 | 是 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

区分主端口和寄存器边界，保留状态对应关系，并按时序语义复核变换。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L146) · [`Abc_CommandAbc9Regio`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L5067)

处理函数中出现的符号 · [`Gia_ManDupRegio`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L5069)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
