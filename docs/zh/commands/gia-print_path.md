# `&print_path`

[English](../../en/commands/gia-print_path.md)

按时序端点类别列出最长组合路径，区分输入到寄存器、寄存器之间和输出路径。

![时序路径端点 → 按起点和终点分类 → 各类最长路径](../figures/gia-print_path.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/flows/safe.blif
strash
&get
&print_path -s
```

输出示例

```text
Grouped critical combinational paths:
 rank paths   lev    source       sink
    1 1         1    PI[0]  pi0   RI[0] ri0
…
  RO->PO : paths =       1  max levels =      1
  RO->RI : paths =       0  max levels =      0
```

## 工作原理

`RI` 是寄存器的数据输入，`RO` 是它的输出。示例中两条 `PI→RI` 路径各跨一层逻辑，之后需等时钟边沿才能从寄存器另一端继续。

输入输出、逻辑节点和层数描述不同维度。先确认电路表示，再选择要比较的字段。

## 参数

```text
&print_path [-N num] [-vsh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-N num` | 要打印的路径组数量 | 10 |
| `-v` | 切换每个路径组打印一条 AIG 路径 | 否 |
| `-s` | 切换打印端点类别摘要 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

`and` 数与映射后的 `nd` 数口径不同。结构统计也无法证明功能等价。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L135) · [`Abc_CommandAbc9PrintPath`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L3075)

处理函数中出现的符号 · [`Gia_ManPrintPath`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L3077)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`print_level`](print_level.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
