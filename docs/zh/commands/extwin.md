# `extwin`

[English](../../en/commands/extwin.md)

从时序 AIG 中按中心对象编号和半径提取局部窗口，供独立优化或验证。

![时序 AIG → 指定对象编号与半径 → 提取局部窗口](../figures/extwin.svg)

## 何时用

本例在普通工作区的与反相图（AIG）上操作。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md)

## 快速上手

```abc
read examples/flows/safe.blif
strash
extwin -N 4 -D 2
print_stats
```

输出示例

```text
interlock                     : i/o =    2/    3  lat =    2  and =      1  lev =  1
```

## 工作原理

`-N` 使用图内部的对象编号。若先重新做结构哈希，编号可能变化，应在当前图上重新定位中心。

寄存器输出提供当前状态，寄存器输入定义下一状态。组合部分相同的两个网络仍可能因初值而产生不同轨迹。

## 参数

```text
extwin [-ND <num>] [-vh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-N num` | 窗口中心对象的编号 | -1 |
| `-D num` | 窗口半径 | 5 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

区分主端口和寄存器边界，保留状态对应关系，并按时序语义复核变换。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L126) · [`Abc_CommandExtWin`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L3262)

处理函数中出现的符号 · [`Abc_NtkDarExtWin`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L3270)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
