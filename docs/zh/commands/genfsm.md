# `genfsm`

[English](../../en/commands/genfsm.md)

按输入、输出、状态和转移行数生成随机 KISS 状态机文件，适合测试有限状态机工具。

![状态数与端口数 → 随机生成状态转移 → KISS 状态机文件](../figures/genfsm.svg)

## 何时用

要试读 KISS 文件或练习状态机分析时，可先造一个小状态机。

## 快速上手

```abc
genfsm -I 3 -O 1 -S 4 -L 8 machine.kiss
```

生成文件 · `machine.kiss`

## 工作原理

示例把状态机写入 `machine.kiss`。日志可以没有状态表，检查文件时要分清状态数量和转移行数。

生成器用尺寸或结构参数构造测试对象。固定输入参数有助于把后续算法的差异与样本变化分开。

## 参数

```text
genfsm [-IOSLPQ num] [-vh] <file>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-I num` | 输入变量数 | 30 |
| `-O num` | 输出变量数 | 1 |
| `-S num` | 状态变量数 | 20 |
| `-L num` | 描述行数（乘积项数） | 100 |
| `-P num` | 变量出现在输入立方中的概率（百分比） | 10 |
| `-Q num` | 变量出现在输出立方中的概率（百分比） | 100 |
| `-v` | 打印详细信息 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

先用小规模参数，确认输出是内存对象还是磁盘文件，并检查覆盖风险。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L76) · [`Abc_CommandGenFsm`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L893)

处理函数中出现的符号 · [`Abc_GenFsm`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L895)

[`read`](read.md) · [`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [术语表](../glossary.md)
