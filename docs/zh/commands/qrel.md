# `qrel`

[English](../../en/commands/qrel.md)

把时序网络转成描述合法状态转移的组合关系，默认消去主输入变量。

![现态与主输入 → 量化消去主输入 → 现态与次态的转移关系](../figures/qrel.svg)

## 何时用

本例在普通工作区的与反相图（AIG）上操作。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md)

## 快速上手

```abc
read examples/flows/safe.blif
strash
qrel
print_stats
```

输出示例

```text
interlock                     : i/o =    4/    1  lat =    0  and =      7  lev =  4
```

## 工作原理

两位状态各有当前值和下一拍值，组成结果中的四个输入。输出为真表示至少存在一种 `en` 取值可完成该转移。

寄存器输出提供当前状态，寄存器输入定义下一状态。组合部分相同的两个网络仍可能因初值而产生不同轨迹。

## 参数

```text
qrel [-qvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-I num` | 源码 · 指定变量下标 `iVar` | — |
| `-q` | 对输入变量做量化 | 是 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

区分主端口和寄存器边界，保留状态对应关系，并按时序语义复核变换。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L145) · [`Abc_CommandQuaRel`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L3165)

处理函数中出现的符号 · [`Abc_NtkTransRel`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L3169) · [`Abc_NtkGetChoiceNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L3209) · [`Abc_NtkStrash`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L3223)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
