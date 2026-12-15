# `double`

[English](../../en/commands/double.md)

在一个网络内并排放置两份 SOP 电路，便于构造双副本实验。

![一份 pilot → 分别保留两份电路的端口 → 两份电路并行 · 与共享输入的 append 不同，double 连端口也复制。两份电路都是七层，因此并行后的深度仍为七层。](../figures/double.svg)

## 何时用

示例准备步骤 · [`read`](read.md)

## 快速上手

```abc
read examples/pilot.blif
double
print_stats
```

输出示例

```text
pilot_2x                      : i/o =   20/    6  lat =    0  nd =    28  edge =     58  cube =    38  lev = 7
```

## 工作原理

两份网络并行放置，输入数从 10 变为 20，输出数从 3 变为 6。两条路径并排而非串联，最长路径仍为 7 层。

普通逻辑网络的节点可以有多个扇入，并以局部布尔函数描述。换成 SOP 后，每个乘积项对应一个立方体。

## 参数

```text
double [-vh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

先检查节点函数表示。转成 SOP 时，少量输入也可能展开成大量乘积项。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L141) · [`Abc_CommandDouble`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L2597)

处理函数中出现的符号 · [`Abc_NtkDouble`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L2603)

[`sop`](sop.md) · [`strash`](strash.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [术语表](../glossary.md)
