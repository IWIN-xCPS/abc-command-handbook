# `irws`

[English](../../en/commands/irws.md)

用 Ivy 做时序 AIG 重写，允许在寄存器相关结构中寻找替换。后续应采用时序等价检查。

![寄存器相关逻辑 → Ivy 时序重写 → 随后做时序等价验证](../figures/irws.svg)

## 何时用

本例在普通工作区的与反相图（AIG）上操作。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md)

## 快速上手

```abc
read examples/flows/bug.blif
strash
irws
print_stats
```

输出示例

```text
pipeline                      : i/o =    1/    1  lat =    2  and =      1  lev =  1
```

## 工作原理

示例的 `lat = 2`、`and = 1` 分别计量状态存储和组合逻辑。即使两项都没变，也应检查相同初态和输入序列下的输出轨迹。

寄存器输出提供当前状态，寄存器输入定义下一状态。组合部分相同的两个网络仍可能因初值而产生不同轨迹。

## 参数

```text
irws [-zvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-l` | 源码 · 切换更新层级的设置 | — |
| `-z` | 切换是否允许零收益替换 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

区分主端口和寄存器边界，保留状态对应关系，并按时序语义复核变换。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L105) · [`Abc_CommandIRewriteSeq`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L510)

处理函数中出现的符号 · [`Abc_NtkIvyRewriteSeq`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L514)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
