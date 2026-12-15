# `&retime`

[English](../../en/commands/gia-retime.md)

前向移动寄存器穿过组合逻辑，以迭代上限控制重定时过程。只适用于已有寄存器的图。

![逻辑前的寄存器 → 向前移动并穿过逻辑 → 新的流水级边界](../figures/gia-retime.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/flows/safe.blif
strash
&get
&retime -N 2
&ps
```

输出示例

```text
interlock : i/o =      1/      1  ff =      3  and =       3  lev =    2 (   1.00)  mem = 0.00 MB
```

## 工作原理

示例中寄存器由 2 位增至 3 位，最大层数由 1 增至 2。`-N 2` 只限制迭代次数，无法保证得到更短的组合路径。

重定时沿逻辑边移动寄存器来重分配各级组合深度。移动后需要满足反馈环和初始状态约束。

## 参数

```text
&retime [-N <num>] [-vh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-N num` | 增量迭代次数 | 100 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

同时检查寄存器数与最长路径。改变状态编码后要进行时序验证。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L131) · [`Abc_CommandAbc9Retime`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L3693)

处理函数中出现的符号 · [`Gia_ManRetimeForward`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L3734)

[`retime`](retime.md) · [`dsec`](dsec.md) · [`print_level`](print_level.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
