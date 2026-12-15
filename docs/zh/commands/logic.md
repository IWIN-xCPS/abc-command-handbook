# `logic`

[English](../../en/commands/logic.md)

把结构哈希后的 AIG 转成以积之和表示节点函数的逻辑网络，供要求 SOP 输入的命令使用。

![从 pilot 的 AIG 开始 → 逐个转换二输入与节点 → 统计输入边 · 20 个节点各有两条输入边，因此报告 40 条边。即使多个门共享同一信号，连到各门的边也要分别统计。](../figures/logic.svg)

## 何时用

本例在普通工作区的与反相图（AIG）上操作。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md)

## 快速上手

```abc
read examples/pilot.blif
strash
logic
print_stats
```

输出示例

```text
pilot                         : i/o =   10/    3  lat =    0  nd =    20  edge =     40  cube =    20  lev = 7
```

## 工作原理

原图有 20 个二输入与节点。转换后 `nd = 20`、`edge = 40`，每个节点保留两条输入边。

普通逻辑网络的节点可以有多个扇入，并以局部布尔函数描述。换成 SOP 后，每个乘积项对应一个立方体。

## 参数

```text
logic [-h]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-h` | 显示命令用法 | — |

## 易错点

先检查节点函数表示。转成 SOP 时，少量输入也可能展开成大量乘积项。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L112) · [`Abc_CommandLogic`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L271)

处理函数中出现的符号 · [`Abc_NtkToLogic`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L303)

[`sop`](sop.md) · [`strash`](strash.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [术语表](../glossary.md)
