# `&psig`

[English](../../en/commands/gia-psig.md)

从寄存器周边的组合逻辑识别使能、置位和复位信号，检查时序控制结构。

![寄存器输入逻辑 → 识别控制模式 → 使能、置位与复位](../figures/gia-psig.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/flows/safe.blif
strash
&get
&psig
```

输出示例

```text
Flops with set/reset =      2. Flops with enable =      0.
Set signals (total = 0  driven = 0)
Reset signals (total = 1  driven = 2)
Enable signals (total = 0  driven = 0)
```

## 工作原理

`Reset signals (total = 1 driven = 2)` 表示识别出一根复位信号，共控制两位寄存器。可用这两个数字区分控制信号数量和覆盖的状态位数。

输入输出、逻辑节点和层数描述不同维度。先确认电路表示，再选择要比较的字段。

## 参数

```text
&psig [-rh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-r` | 切换打印置位和复位信号 | 是 |
| `-h` | 显示命令用法 | — |

## 易错点

`and` 数与映射后的 `nd` 数口径不同。结构统计也无法证明功能等价。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L128) · [`Abc_CommandAbc9PSig`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L2641)

处理函数中出现的符号 · [`Abc_CommandAbc9PSigs`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L2661) · [`Gia_ManDetectSeqSignals`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L2669)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`print_level`](print_level.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
