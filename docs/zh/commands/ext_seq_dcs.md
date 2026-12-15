# `ext_seq_dcs`

[English](../../en/commands/ext_seq_dcs.md)

将时序 AIG 的不可达状态提取为外部无关项。改变复位条件后需重新评估这些状态。

![时序 AIG → 找出不可达状态 → 外部无关项](../figures/ext_seq_dcs.svg)

## 何时用

本例在普通工作区的与反相图（AIG）上操作。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md)

别名与简写 · `esd`

## 快速上手

```abc
read examples/flows/safe.blif
strash
ext_seq_dcs
print_stats
```

输出示例

```text
interlock                     : i/o =    1/    1  lat =    2  and =      3  lev =  1
exdc                          : i/o =    2/    3  lat =    0  nd =     3  edge =      4  cube =     3  lev = 2
```

## 工作原理

互锁电路中两位状态不可能同时为 1。统计里的 `exdc` 单独列出两个输入，对应状态空间的两个维度。

寄存器输出提供当前状态，寄存器输入定义下一状态。组合部分相同的两个网络仍可能因初值而产生不同轨迹。

## 参数

```text
ext_seq_dcs [-vh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-v` | 打印详细信息 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

区分主端口和寄存器边界，保留状态对应关系，并按时序语义复核变换。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L83) · [`Abc_CommandExtSeqDcs`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L133)

处理函数中出现的符号 · [`Abc_NtkExtractSequentialDcs`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L138)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
