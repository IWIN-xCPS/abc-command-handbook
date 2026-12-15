# `mfs2`

[English](../../en/commands/mfs2.md)

在逻辑网络上用无关条件搜索替换，支持调整局部窗口，也可利用归纳检查信息。

![用 -W 和 -M 限制窗口 → 推导无关条件 → 搜索替代实现](../figures/mfs2.svg)

## 何时用

本例使用普通工作区中已映射到查找表的网络。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`if`](if.md)

## 快速上手

```abc
read examples/pilot.blif
strash
if -K 4
mfs2
print_stats
```

输出示例

```text
pilot                         : i/o =   10/    3  lat =    0  nd =     7  edge =     24  cube =    13  lev = 3
```

## 工作原理

`-W` 限制沿扇出方向检查的层数，`-M` 限制整个窗口的节点数。即使深度很小，扇出很大的窗口仍可能触及节点数上限。

普通逻辑网络的节点可以有多个扇入，并以局部布尔函数描述。换成 SOP 后，每个乘积项对应一个立方体。

## 参数

```text
mfs2 [-WFDMLCZNI <num>] [-daeijlvwh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-W <num>` | 传递扇出锥的层数（num ≥ 0） | 2 |
| `-F <num>` | 跳过高扇出节点所用的扇出数上限（num ≥ 1） | 30 |
| `-D <num>` | 尝试处理的节点最大深度（0 表示不限） | 20 |
| `-M <num>` | 候选窗口的节点数上限（0 表示不限） | 300 |
| `-L <num>` | 再综合后允许的节点层数最大增量（num ≥ 0） | 0 |
| `-C <num>` | 单次 SAT 求解的冲突数上限（0 表示不限） | 5000 |
| `-Z <num>` | 固定前 num 个逻辑节点，0 表示不固定 | 0 |
| `-N <num>` | 尝试处理的节点数上限（0 表示全部） | 0 |
| `-I num` | 额外插入的时间帧数 | 0 |
| `-d` | 切换冗余消除 | 否 |
| `-a` | 在仅优化面积和同时优化面积与边数之间切换 | area+edges |
| `-e` | 切换高强度重代入搜索 | 否 |
| `-i` | 切换使用归纳无关条件 | 否 |
| `-j` | 在启用 -i 时切换是否使用全部触发器 | 否 |
| `-l` | 切换无关项推导 | 否 |
| `-v` | 切换优化摘要输出 | 否 |
| `-w` | 切换各节点的详细统计 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

先检查节点函数表示。转成 SOP 时，少量输入也可能展开成大量乘积项。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L72) · [`Abc_CommandMfs2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L401)

处理函数中出现的符号 · [`Abc_NtkPerformMfs`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L403) · [`Abc_NtkMfsAfterICheck`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L404) · [`Sfm_ParSetDefault`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L409)

[`sop`](sop.md) · [`strash`](strash.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`if`](if.md) · [术语表](../glossary.md)
