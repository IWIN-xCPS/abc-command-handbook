# `fx`

[English](../../en/commands/fx.md)

在积之和表达式中找出多处重复的除子，抽成新节点以减少文字总数。

![abc、abd、abe → 提取公因式 x = ab → xc、xd、xe · 原来三项共用九个文字。定义 x 用两个，三个短乘积项再用六个，总共八个。](../figures/fx.svg)

## 何时用

示例准备步骤 · [`read`](read.md) → [`sop`](sop.md)

## 快速上手

```abc
read examples/pilot.blif
sop
fx
print_stats
```

输出示例

```text
pilot                         : i/o =   10/    3  lat =    0  nd =    14  edge =     29  cube =    19  lev = 7
```

## 工作原理

例如 `abc`、`abd`、`abe` 共含 `ab`，原来共有 9 个文字。设 `x = ab` 后，`xc`、`xd`、`xe` 加上 `x` 的定义共用 8 个文字。

普通逻辑网络的节点可以有多个扇入，并以局部布尔函数描述。换成 SOP 后，每个乘积项对应一个立方体。

## 参数

```text
fx [-SDNWMP <num>] [-sdzcnxvwh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-S <num>` | 最多考虑的单立方项除子数 | 20000 |
| `-D <num>` | 最多考虑的双立方项除子数 | 30000 |
| `-N <num>` | 本次运行最多提取的除子数 | 1000000 |
| `-W <num>` | 待提取除子的权重下限 | 0 |
| `-M <num>` | 待提取除子的文字数上限 | 4 |
| `-P <num>` | 立方项对的数量超过此上限时跳过 fx | 1000000000 |
| `-s` | 只使用单立方项除子 | 否 |
| `-d` | 只使用双立方项除子 | 否 |
| `-z` | 允许使用零权重除子 | 否 |
| `-c` | 二值情形下使用反函数 | 是 |
| `-n` | 使用新版快速提取算法 | 是 |
| `-x` | 只使用规范除子（AND、XOR、MUX） | 否 |
| `-v` | 打印详细信息 | 否 |
| `-w` | 打印附加信息 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

先检查节点函数表示。转成 SOP 时，少量输入也可能展开成大量乘积项。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L119) · [`Abc_CommandFastExtract`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L732)

处理函数中出现的符号 · [`Abc_NtkFxPerform`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L734) · [`Abc_NtkSetDefaultFxParams`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L740) · [`Abc_NtkGetCubePairNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L863) · [`Abc_NtkFastExtract`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L873) · [`Abc_NtkFxuFreeInfo`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L874)

[`sop`](sop.md) · [`strash`](strash.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [术语表](../glossary.md)
