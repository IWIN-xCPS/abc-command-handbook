# `onehot`

[English](../../en/commands/onehot.md)

将时序逻辑网络的自然二进制状态编码转换为独热编码，以更多寄存器换取不同的译码逻辑。

![两位二进制编码 → 为每个状态分配一位 → 四个独热寄存器 · 从最右端的状态 0 开始编号。二进制 01 只使状态位 1 有效。](../figures/onehot.svg)

## 何时用

示例准备步骤 · [`read`](read.md)

## 快速上手

```abc
read examples/flows/safe.blif
onehot
print_stats
```

输出示例

```text
interlock                     : i/o =    1/    1  lat =    4  nd =     9  edge =     18  cube =     9  lev = 3
```

## 工作原理

两位二进制可表示四个状态，本例转换后使用四个寄存器。即使并非所有状态都可达，编码仍为它们分配位置。

寄存器输出提供当前状态，寄存器输入定义下一状态。组合部分相同的两个网络仍可能因初值而产生不同轨迹。

## 参数

```text
onehot [-h]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-h` | 显示命令用法 | — |

## 易错点

区分主端口和寄存器边界，保留状态对应关系，并按时序语义复核变换。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L110) · [`Abc_CommandOneHot`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L903)

处理函数中出现的符号 · [`Abc_NtkConvertOnehot`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L907)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`dsec`](dsec.md) · [`read`](read.md) · [术语表](../glossary.md)
