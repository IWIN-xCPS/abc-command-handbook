# `clockgate`

[English](../../en/commands/clockgate.md)

利用寄存器更新对输出不可观测的条件生成时钟门控。可另给关心网络限制分析范围。

![比较 D 和 Q → 相等时保持 Q → 需要更新时放行时钟 · 当 D = Q 时，时钟沿只会写回相同的值，可以屏蔽这次更新。D 改变后，在允许更新的时钟沿采样新值。](../figures/clockgate.svg)

## 何时用

本例在普通工作区的与反相图（AIG）上操作。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md)

别名与简写 · `cg`

## 快速上手

```abc
read examples/flows/safe.blif
strash
clockgate
print_stats
```

输出示例

```text
interlock                     : i/o =    1/    1  lat =    2  and =      3  lev =  1
```

## 工作原理

若下一拍要写入的值与当前值相同，保持寄存器就不会改变状态。示例处理后仍有两个寄存器，门控收益不能仅从这个数量判断。

寄存器输出提供当前状态，寄存器输入定义下一状态。组合部分相同的两个网络仍可能因初值而产生不同轨迹。

## 参数

```text
clockgate [-LNDCVK <num>] [-avwh] <file>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-L num` | 时钟门控单元所在逻辑层级上限 | 25 |
| `-N num` | 每个寄存器的候选数上限 | 1000 |
| `-D num` | 考虑的可观测性无关项（ODC）层数上限 | 0 |
| `-C num` | 单节点冲突次数上限 | 10 |
| `-V num` | 重建 SAT 求解器所需的最少变量数 | 1000 |
| `-K num` | 重建 SAT 求解器所需的最少寄存器数 | 10 |
| `-a` | 切换是否仅以面积最小化为目标 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-w` | 切换是否输出更详细的信息 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

区分主端口和寄存器边界，保留状态对应关系，并按时序语义复核变换。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L125) · [`Abc_CommandClockGate`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L3101)

处理函数中出现的符号 · [`Abc_NtkDarClockGate`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L3107) · [`Cgt_SetDefaultParams`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L3111) · [`Io_Read`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L3206)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
