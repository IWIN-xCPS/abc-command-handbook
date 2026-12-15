# `addbuffs`

[English](../../en/commands/addbuffs.md)

在逻辑网络插入缓冲器以平衡组合输入到输出的路径。比较插入前后的 `nd` 可估计额外节点开销。

![短路一层，长路两层 → 给短路加一级缓冲 → 两条路径均为两层 · 三角形表示缓冲器。它透传 f 的输出，只增加一级，不改变 y 的逻辑值。](../figures/addbuffs.svg)

## 何时用

示例准备步骤 · [`read`](read.md)

## 快速上手

```abc
read examples/pilot.blif
addbuffs
print_stats
```

输出示例

```text
pilot                         : i/o =   10/    3  lat =    0  nd =    47  edge =     62  cube =    52  lev = 7
```

## 工作原理

默认比较从输入和从输出两个方向插入缓冲器的结果，保留节点较少的一份。示例从 14 个节点增到 47 个，最长路径仍为 7 层。

普通逻辑网络的节点可以有多个扇入，并以局部布尔函数描述。换成 SOP 后，每个乘积项对应一个立方体。

## 参数

```text
addbuffs [-I num] [-drvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-I <num>` | 细化迭代次数 | 1000 |
| `-d` | 切换是否只按组合输入到组合输出的层级顺序处理 | 否 |
| `-r` | 切换是否只按组合输出到组合输入的层级顺序处理 | 否 |
| `-v` | 切换优化摘要输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

先检查节点函数表示。转成 SOP 时，少量输入也可能展开成大量乘积项。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L78) · [`Abc_CommandAddBuffs`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L647)

处理函数中出现的符号 · [`Abc_NtkAddBuffs`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L649)

[`sop`](sop.md) · [`strash`](strash.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [术语表](../glossary.md)
