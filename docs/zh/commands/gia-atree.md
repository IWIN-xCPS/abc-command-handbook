# `&atree`

[English](../../en/commands/gia-atree.md)

从输出反向识别加法树。可增加观察输出，让内部算术结构在新图中可见。

![输出各位 → 回溯和位与进位 → 加法树结构 · 全加器的和保持当前位权，进位的位权是它的两倍。](../figures/gia-atree.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/lab/adder8.blif
strash
&get
&atree -v
&ps
```

输出示例

```text
AIG nodes = 72.  Cuts = 308.  Cuts/Node = 4.28.  Ints/Node = 21.49.
Adders = 56.  Total cuts = 104.  Hashed cuts = 48.  Hashed/Adders = 0.86.
Collected 8 boxes.
…
On top of 9 COs, created 0 new adder outputs.
adder8   : i/o =     17/      9  and =      72  lev =   18 (  11.78)  mem = 0.00 MB
```

## 工作原理

示例报告 `Detected 8 FAs/HAs`，而新增加法器输出为 0。识别已有加法器与额外引出内部信号是两件事。

输入输出、逻辑节点和层数描述不同维度。先确认电路表示，再选择要比较的字段。

## 参数

```text
&atree [-ecvwh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-e` | 切换是否增加额外输出 | 否 |
| `-c` | 切换是否复制完整的 AIG | 否 |
| `-v` | 切换详细信息输出 | 否 |
| `-w` | **不生效**。不会增加诊断信息。 | — |
| `-h` | 显示命令用法 | — |

## 易错点

`and` 数与映射后的 `nd` 数口径不同。结构统计也无法证明功能等价。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L76) · [`Abc_CommandAbc9ATree`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L342)

处理函数中出现的符号 · [`Gia_PolynCoreDetectTest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L344) · [`Abc_CommandAbc9Esop`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L372)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`print_level`](print_level.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
