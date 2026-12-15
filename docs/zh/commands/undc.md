# `undc`

[English](../../en/commands/undc.md)

用自由输入表示初态未指定的寄存器，使验证时能明确选择这些初始值。

![两个未知初值 → 复位时取两个自由输入 → 共用一个控制寄存器 · 启动时每个自由输入指定一个未知位，随后共享控制将两路都切回正常更新。](../figures/undc.svg)

## 何时用

示例准备步骤 · [`read`](read.md) → [`init`](init.md)

## 快速上手

```abc
read examples/flows/bug.blif
init -d
undc
print_stats
```

输出示例

```text
The number of converted latches with DC values = 2.
pipeline                      : i/o =    3/    1  lat =    3  nd =     6  edge =     10  cube =     7  lev = 2
```

## 工作原理

示例为两个未指定初值的寄存器各增加一个输入，共用一个控制寄存器。控制位只在首帧选择外部初值，因此输入数和寄存器数都变为三。

寄存器输出提供当前状态，寄存器输入定义下一状态。组合部分相同的两个网络仍可能因初值而产生不同轨迹。

## 参数

```text
undc [-ch]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-c` | 切换对 logic、undc、st、zero 流程产生的反例进行转换 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

区分主端口和寄存器边界，保留状态对应关系，并按时序语义复核变换。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L109) · [`Abc_CommandUndc`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L813)

处理函数中出现的符号 · [`Abc_NtkCollectLatchValuesStr`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L849) · [`Abc_CexTransformUndc`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L860) · [`Abc_CexFree`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L863) · [`Abc_NtkConvertDcLatches`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L881)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`init`](init.md) · [术语表](../glossary.md)
