# `extract`

[English](../../en/commands/extract.md)

在多输入异或或与逻辑中寻找重复子式，让多个分支共用一份计算。

![重复的 AND 或 XOR 子式 → 只计算一次 → 多条分支共用结果 · 复用 a·b 消除一次重复计算。下方加法器示例共节省四个与节点，深度仍为 18。](../figures/extract.svg)

## 何时用

本例在普通工作区的与反相图（AIG）上操作。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md)

## 快速上手

```abc
read examples/lab/adder8.blif
strash
extract
print_stats
```

输出示例

```text
adder8                        : i/o =   17/    9  lat =    0  and =     68  lev = 18
```

## 工作原理

示例加法器的 `and` 从 72 降到 68，`lev` 保持 18。提取后多个分支可以共享原来独立计算的局部结果，最长进位路径未必会缩短。

普通逻辑网络的节点可以有多个扇入，并以局部布尔函数描述。换成 SOP 后，每个乘积项对应一个立方体。

## 参数

```text
extract [-K <num>] [-avh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-K <num>` | 参与提取的门的最小输入数 | 3 |
| `-a` | 切换提取多输入异或门或多输入与门 | XOR |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

先检查节点函数表示。转成 SOP 时，少量输入也可能展开成大量乘积项。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L132) · [`Abc_CommandExtract`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L2077)

处理函数中出现的符号 · [`Abc_NtkShareXor`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L2079)

[`sop`](sop.md) · [`strash`](strash.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [术语表](../glossary.md)
