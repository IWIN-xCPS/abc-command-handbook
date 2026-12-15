# `dualrail`

[English](../../en/commands/dualrail.md)

用双轨编码表示逻辑值，构造可检查输出是否为未知值 X 的 miter。

![两个寄存器 → 每位改用双轨编码 → 用四位跟踪未知值 X · 每位用两条轨表示，从而可以编码未知值。两个原寄存器因此需要四个编码位。](../figures/dualrail.svg)

## 何时用

本例在普通工作区的与反相图（AIG）上操作。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md)

## 快速上手

```abc
read examples/flows/bug.blif
strash
dualrail
print_stats
```

输出示例

```text
pipeline                      : i/o =    1/    1  lat =    4  and =      7  lev =  3
```

## 工作原理

示例把两个寄存器扩成四个，体现了每位状态使用两条轨道。默认检测未知值，`-z` 和 `-o` 分别改查 0 和 1。

寄存器输出提供当前状态，寄存器输入定义下一状态。组合部分相同的两个网络仍可能因初值而产生不同轨迹。

## 参数

```text
dualrail [-I num] [-txfczovh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-I num` | 从首个主输入开始按三值处理的输入数 | 0 |
| `-t` | 切换是否对所有寄存器使用三值初态 | const0 init values |
| `-x` | 切换是否对初态为无关值的寄存器使用三值初态 | const0 init values |
| `-f` | 切换比较寄存器或主输出 | POs |
| `-c` | 切换是否取反差异电路的输出 | 否 |
| `-z` | 切换检查主输出等于 0 或等于 X | 否 |
| `-o` | 切换检查主输出等于 1 或等于 X | 否 |
| `-v` | **不生效**。不改变输出的详细程度。 | — |
| `-h` | 显示命令用法 | — |

## 易错点

区分主端口和寄存器边界，保留状态对应关系，并按时序语义复核变换。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L94) · [`Abc_CommandDualRail`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L994)

处理函数中出现的符号 · [`Abc_NtkFindDcLatches`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L996) · [`Abc_NtkToDar`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L1071) · [`Saig_ManDupDual`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L1072) · [`Aig_ManStop`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L1073) · [`Abc_NtkFromAigPhase`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L1074)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
