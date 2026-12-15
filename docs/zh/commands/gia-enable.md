# `&enable`

[English](../../en/commands/gia-enable.md)

在寄存器输入上插入保持自身状态的选择路径来表达使能。去除模式用于已有使能结构。

![新数据 D 与状态 Q → 使能信号选择 D 或 Q → 更新数据或保持状态 · 选择器驱动寄存器。EN 为 0 时反馈当前 Q，为 1 时在下一个时钟沿载入 D。](../figures/gia-enable.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/flows/bug.blif
strash
&get
&enable
&ps
```

输出示例

```text
pipeline : i/o =      2/      1  ff =      2  and =       7  lev =    2 (   1.67)  mem = 0.00 MB
```

## 工作原理

本例增加一个使能输入，两个寄存器共用它。每个寄存器前的选择器在新值和旧值间切换，故 `ff` 仍为 2，`and` 从 1 增到 7。

寄存器输出提供当前状态，寄存器输入定义下一状态。组合部分相同的两个网络仍可能因初值而产生不同轨迹。

## 参数

```text
&enable [-rvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-r` | 切换添加或移除使能信号 | add |
| `-v` | **不生效**。不改变输出的详细程度。 | — |
| `-h` | 显示命令用法 | — |

## 易错点

区分主端口和寄存器边界，保留状态对应关系，并按时序语义复核变换。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L132) · [`Abc_CommandAbc9Enable`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L3758)

处理函数中出现的符号 · [`Gia_ManRemoveEnables`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L3787) · [`Gia_ManDupSelf`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L3789)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
