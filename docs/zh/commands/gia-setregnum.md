# `&setregnum`

[English](../../en/commands/gia-setregnum.md)

把末尾若干对输入输出解释为寄存器边界。只有端口已经按此约定排列时才应手动指定。

![末尾 N 对输入与输出 → 解释为 Q 端与 D 端 → 形成 N 个寄存器边界](../figures/gia-setregnum.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&setregnum -N 1
&ps
```

输出示例

```text
pilot    : i/o =      9/      2  ff =      1  and =      20  lev =    7 (   5.33)  mem = 0.00 MB
```

## 工作原理

每对寄存器端口中，一个提供当前状态，另一个给出下一状态。这里重新解释边界，不综合寄存器逻辑。本例将 10 入 3 出的接口重新解释为 9 入 2 出，`ff = 1`。仅用它观察端口计数的变化。

寄存器输出提供当前状态，寄存器输入定义下一状态。组合部分相同的两个网络仍可能因初值而产生不同轨迹。

## 参数

```text
&setregnum [-N num] [-h]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-N num` | 设置寄存器数量 | 0 |
| `-h` | 显示命令用法 | — |

## 易错点

区分主端口和寄存器边界，保留状态对应关系，并按时序语义复核变换。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L128) · [`Abc_CommandAbc9SetRegNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L3474)

处理函数中出现的符号 · [`Gia_ManCiNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L3504) · [`Gia_ManCoNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L3509)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
