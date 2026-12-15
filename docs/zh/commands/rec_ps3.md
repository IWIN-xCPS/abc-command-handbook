# `rec_ps3`

[English](../../en/commands/rec_ps3.md)

查看当前 LMS 库中已记录的 AIG 子图统计，用于判断新增样本是否扩展了库。

![LMS 记录库 → 示例含 29 个子图 → 对应 23 个函数类 · 29 个子图分入 23 个函数类，因此至少有一个函数有多种实现。](../figures/rec_ps3.svg)

## 何时用

示例准备步骤 · [`rec_start3`](rec_start3.md) → [`read`](read.md) → [`strash`](strash.md) → [`rec_add3`](rec_add3.md)

## 快速上手

```abc
rec_start3 -K 6
read examples/pilot.blif
strash
rec_add3
rec_ps3
rec_stop3
```

输出示例

```text
File name is not given on the command line. Starting a new record.
Library with 6 vars has 23 classes and 29 AIG subgraphs with 74 AND nodes.
Subgraphs tried                             =         97. (100.00 %)
…
Runtime: Other  =     0.00 sec (  0.00 %)
Runtime: TOTAL  =     0.00 sec (100.00 %)
```

## 工作原理

试例的 23 个函数类对应 29 个子图，说明至少一类有多种实现。报告中的 74 个 AND 是整个库的规模，和当前设计的 AND 数分开计算。

子图记录库按局部功能收集实现，后续匹配可复用已经找到的结构。库和当前网络有独立的生命周期。

## 参数

```text
rec_ps3 [-h]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-p` | 源码 · 切换打印库内容 | — |
| `-h` | 显示命令用法 | — |

## 易错点

先核对库代际、变量上限和初始化步骤。换库前保存需要保留的记录。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L120) · [`Abc_CommandRecPs3`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L1888)

处理函数中出现的符号 · [`Abc_NtkRecIsRunning3`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L1905) · [`Abc_NtkRecPs3`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L1910)

[`rec_start3`](rec_start3.md) · [`rec_add3`](rec_add3.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
