# `iso`

[English](../../en/commands/iso.md)

比较各输出的时序影响锥，删除结构同构的重复输出，减少待检性质数量。

![各输出的影响锥 → 查找同构结构 → 删除重复性质](../figures/iso.svg)

## 何时用

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`addflop`](addflop.md)

## 快速上手

```abc
read examples/pilot.blif
strash
addflop
iso
print_stats
```

输出示例

```text
     0 finished...Reduced 3 outputs to 3 outputs.  Time =     0.00 sec
pilot                         : i/o =   10/    3  lat =    0  and =     20  lev =  7
```

## 工作原理

`Reduced 3 outputs to 3 outputs` 表示这次没有删掉同构目标。输出数不变时，内部仍可能清理掉无用寄存器。

寄存器输出提供当前状态，寄存器输入定义下一状态。组合部分相同的两个网络仍可能因初值而产生不同轨迹。

## 参数

```text
iso [-vh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

区分主端口和寄存器边界，保留状态对应关系，并按时序语义复核变换。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L117) · [`Abc_CommandIso`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L1961)

处理函数中出现的符号 · [`Abc_NtkToDar`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L2002) · [`Saig_ManIsoReduce`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L2003) · [`Abc_NtkFromAigPhase`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L2004) · [`Aig_ManStop`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L2006)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [`addflop`](addflop.md) · [术语表](../glossary.md)
