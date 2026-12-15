# `init`

[English](../../en/commands/init.md)

按统一策略或逐位字符串重设锁存器初态。字符串长度必须等于锁存器数。

![两个锁存器 → 依序设置 -S 01 → q₀ = 0，q₁ = 1 · 最左字符对应网络顺序中的第一个锁存器。复用初值串前先核对寄存器顺序。](../figures/init.svg)

## 何时用

本例在普通工作区的与反相图（AIG）上操作。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md)

## 快速上手

```abc
read examples/flows/bug.blif
strash
init -S 01
print_stats
```

输出示例

```text
pipeline                      : i/o =    1/    1  lat =    2  and =      1  lev =  1
```

## 工作原理

`-S 01` 按锁存器顺序将第一位置 0、第二位置 1。此路径把字符 0 和 1 之外的值按无关初值处理。

寄存器输出提供当前状态，寄存器输入定义下一状态。组合部分相同的两个网络仍可能因初值而产生不同轨迹。

## 参数

```text
init [-zordcnh] [-S <init_string>]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-S str` | 可选的初态字符串 | unused |
| `-z` | 将初态设为全零 | 否 |
| `-o` | 将初态设为全一 | 否 |
| `-r` | 随机设置初态 | 否 |
| `-d` | 将初态设为无关值 | 否 |
| `-c` | 以反例中出错帧的状态为初态，并运行 zero | 否 |
| `-n` | 以反例中出错帧的下一状态为初态，并运行 zero | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

区分主端口和寄存器边界，保留状态对应关系，并按时序语义复核变换。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L107) · [`Abc_CommandInit`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L583)

处理函数中出现的符号 · [`Abc_LatchSetInit0`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L656) · [`Abc_LatchSetInit1`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L658) · [`Abc_LatchSetInitDc`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L660) · [`Saig_ManReturnFailingState`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L690) · [`Abc_NtkToDar`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L708)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
