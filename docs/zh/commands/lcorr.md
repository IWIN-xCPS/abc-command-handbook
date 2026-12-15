# `lcorr`

[English](../../en/commands/lcorr.md)

用一步归纳寻找始终取相同值的寄存器，合并可证明的对应关系以缩小时序电路。

![寄存器初态 00 → 施加 en = 1 得到 10 → 排除这对寄存器的合并 · 只要找到一个两寄存器取值不同的可达状态，就可以排除合并。](../figures/lcorr.svg)

## 何时用

本例在普通工作区的与反相图（AIG）上操作。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md)

## 快速上手

```abc
read examples/flows/safe.blif
strash
lcorr
print_stats
```

输出示例

```text
interlock                     : i/o =    1/    1  lat =    2  and =      3  lev =  1
```

## 工作原理

初态相同只提供候选。本例两个寄存器都从 0 开始，但输入 `en=1` 一拍后状态为 `10`，因此不能直接合并。

寄存器输出提供当前状态，寄存器输入定义下一状态。组合部分相同的两个网络仍可能因初值而产生不同轨迹。

## 参数

```text
lcorr [-PCSX num] [-nvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-P num` | 作为前缀的时间帧数 | 0 |
| `-C num` | 冲突次数上限 | 1000 |
| `-S num` | SAT 变量数上限 | 1000 |
| `-X num` | 改善很小或没有改善的迭代次数 | 0 |
| `-n` | 切换是否使用新算法 | 是 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

区分主端口和寄存器边界，保留状态对应关系，并按时序语义复核变换。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L120) · [`Abc_CommandLcorr`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L2487)

处理函数中出现的符号 · [`Abc_NtkDarLcorr`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L2497) · [`Abc_NtkDarLcorrNew`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L2498)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
