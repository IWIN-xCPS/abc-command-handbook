# `read_init`

[English](../../en/commands/read_init.md)

依据 BENCH 初态文件设置已载入网络的寄存器初值。核实文件中的状态名与设计对应。

![BENCH 初态文件 → 匹配寄存器名称 → 更新寄存器初值](../figures/read_init.svg)

## 何时用

本例在普通工作区的与反相图（AIG）上操作。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md)

别名与简写 · `ri`

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
read examples/flows/bug.blif
strash
read_init state.init
```

## 工作原理

处理函数先复制网络再装入寄存器初值。用 `print_latch` 检查各类初值数量的变化。

寄存器输出提供当前状态，寄存器输入定义下一状态。组合部分相同的两个网络仍可能因初值而产生不同轨迹。

## 参数

```text
read_init [-h] <file>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-h` | 显示命令摘要 | — |

## 易错点

区分主端口和寄存器边界，保留状态对应关系，并按时序语义复核变换。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L134) · [`IoCommandReadInit`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L1273)

处理函数中出现的符号 · [`Extra_FileNameGenericAppend`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L1307) · [`Abc_NtkDup`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L1315) · [`Io_ReadBenchInit`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L1316)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
