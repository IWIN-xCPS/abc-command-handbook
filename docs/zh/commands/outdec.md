# `outdec`

[English](../../en/commands/outdec.md)

对 AIG 的第一个输出做质蕴含项分解。此实现只处理含一个或两个文字的项。

![AIG 首个输出 → 查找质蕴含项 → 每项含 1 或 2 个文字](../figures/outdec.svg)

## 何时用

本例在普通工作区的与反相图（AIG）上操作。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md)

## 快速上手

```abc
read examples/lab/and2.blif
strash
outdec -L 2
print_stats
```

输出示例

```text
Property cone size =      3    1-lit primes =     0    2-lit primes =     1
and2                          : i/o =    2/    2  lat =    0  and =      1  lev =  1
```

## 工作原理

与门的两个输入都必须为 1，缺少任意一个条件都不够。因此日志显示零个单文字项和一个双文字质蕴含项。

普通逻辑网络的节点可以有多个扇入，并以局部布尔函数描述。换成 SOP 后，每个乘积项对应一个立方体。

## 参数

```text
outdec [-Lvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-L num` | 每个质蕴含项的文字数 | 1 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

先检查节点函数表示。转成 SOP 时，少量输入也可能展开成大量乘积项。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L143) · [`Abc_CommandOutdec`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L2730)

处理函数中出现的符号 · [`Abc_NtkDarOutdec`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L2732)

[`sop`](sop.md) · [`strash`](strash.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [术语表](../glossary.md)
