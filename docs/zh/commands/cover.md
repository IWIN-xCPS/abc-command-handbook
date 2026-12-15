# `cover`

[English](../../en/commands/cover.md)

将 AIG 分解成局部积之和或异或积之和，适合考察双层逻辑覆盖与共享。

![与反图 → 提取局部乘积项 → 积之和或异或积之和](../figures/cover.svg)

## 何时用

本例在普通工作区的与反相图（AIG）上操作。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md)

## 快速上手

```abc
read examples/pilot.blif
strash
cover
print_stats
```

输出示例

```text
pilot                         : i/o =   10/    3  lat =    0  nd =     3  edge =     18  cube =     9  lev = 1
```

## 工作原理

示例展开后只剩 3 个局部节点，`cube = 9` 是覆盖表的乘积项总数，`lev = 1` 按逻辑节点计层。

普通逻辑网络的节点可以有多个扇入，并以局部布尔函数描述。换成 SOP 后，每个乘积项对应一个立方体。

## 参数

```text
cover [-IP num] [-sxvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-I num` | 输入数上限 | 8 |
| `-P num` | 乘积项数上限 | 8 |
| `-s` | 切换是否使用积之和（SOP） | 是 |
| `-x` | 切换是否使用异或积之和（ESOP） | 否 |
| `-i` | 源码 · 切换 `fUseInvs` 设置 | — |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

先检查节点函数表示。转成 SOP 时，少量输入也可能展开成大量乘积项。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L142) · [`Abc_CommandCover`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L2869)

处理函数中出现的符号 · [`Abc_NtkSopEsopCover`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L2946)

[`sop`](sop.md) · [`strash`](strash.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [术语表](../glossary.md)
