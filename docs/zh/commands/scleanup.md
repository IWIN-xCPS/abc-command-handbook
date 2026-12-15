# `scleanup`

[English](../../en/commands/scleanup.md)

清理时序 AIG 中的冗余寄存器和无用逻辑。对照前后寄存器数和节点数判断变化。

![两寄存器均从 0 开始 → 次态函数不同 → 两个寄存器均保留 · 在 safe.blif 中，en = 1 使 00 变为 10。仅凭初值相同不能合并 q 和 r。](../figures/scleanup.svg)

## 何时用

本例在普通工作区的与反相图（AIG）上操作。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md)

别名与简写 · `scl`

## 快速上手

```abc
read examples/flows/safe.blif
strash
scleanup
print_stats
```

输出示例

```text
interlock                     : i/o =    1/    1  lat =    2  and =      3  lev =  1
```

## 工作原理

两个寄存器的初态相同，但下一状态逻辑不同。本例清理后仍有两个寄存器、三个与节点。

寄存器输出提供当前状态，寄存器输入定义下一状态。组合部分相同的两个网络仍可能因初值而产生不同轨迹。

## 参数

```text
scleanup [-cenmFSvwh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-c` | 清除经三值仿真判定为恒值的锁存器 | 是 |
| `-e` | 合并数据输入和初态均相同的锁存器 | 是 |
| `-n` | 切换是否保留锁存器名称 | 是 |
| `-m` | 切换是否混合使用三值仿真与符号仿真 | 否 |
| `-F num` | 从起始帧开始执行符号仿真的帧数 | 1 |
| `-S num` | 开始符号饱和处理的帧数 | 512 |
| `-v` | 切换详细输出 | 否 |
| `-w` | 切换更详细的输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

区分主端口和寄存器边界，保留状态对应关系，并按时序语义复核变换。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L121) · [`Abc_CommandSeqCleanup`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L2629)

处理函数中出现的符号 · [`Abc_NtkDarLatchSweep`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L2711)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
