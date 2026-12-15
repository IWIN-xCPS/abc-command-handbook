# `comb`

[English](../../en/commands/comb.md)

在寄存器边界切开时序网络，把当前状态作为输入、下一状态作为输出。用 `-L` 也可给组合网络添加锁存器。

![bug.blif 中的两个寄存器 → 暴露每个寄存器的两端 → 得到单步组合逻辑 · 输入变为 en、q、r，输出包括 bad 和两个下一状态值。若要模拟多拍，需由调用方把相邻两步接起来。](../figures/comb.svg)

## 何时用

本例在普通工作区的与反相图（AIG）上操作。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md)

## 快速上手

```abc
read examples/flows/bug.blif
strash
comb
print_stats
```

输出示例

```text
pipeline                      : i/o =    3/    3  lat =    0  and =      1  lev =  1
```

## 工作原理

两位寄存器各贡献一个输入和一个输出，所以原来的 `1/1` 接口变为 `3/3`，`lat` 变为 0。

寄存器输出提供当前状态，寄存器输入定义下一状态。组合部分相同的两个网络仍可能因初值而产生不同轨迹。

## 参数

```text
comb [-L <num>] [-lh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-L <num>` | 给组合网络添加的锁存器数，0 表示不添加 | 0 |
| `-l` | 切换将锁存器转换为主输入和主输出或直接移除的处理方式 | convert |
| `-h` | 显示命令用法 | — |

## 易错点

区分主端口和寄存器边界，保留状态对应关系，并按时序语义复核变换。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L113) · [`Abc_CommandComb`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L331)

处理函数中出现的符号 · [`Abc_NtkMakeSeq`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L337) · [`Abc_NtkDup`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L386) · [`Abc_NtkMakeComb`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L390)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
