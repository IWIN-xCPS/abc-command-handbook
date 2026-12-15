# `multi`

[English](../../en/commands/multi.md)

把相邻的二输入 AND 合成更大的逻辑节点。输出为逻辑网络，后续可检查积之和或重新映射。

![两级与逻辑 → 将 x 代入 y → 一个三输入与节点 · 若没有其他节点使用中间信号 x，就可以去掉它。新的节点拥有更多扇入。](../figures/multi.svg)

## 何时用

本例在普通工作区的与反相图（AIG）上操作。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md)

## 快速上手

```abc
read examples/pilot.blif
strash
multi
print_stats
```

输出示例

```text
pilot                         : i/o =   10/    3  lat =    0  nd =    13  edge =     33  bdd  =    33  lev = 4
```

## 工作原理

例如 `(a ∧ b) ∧ c` 可以重组为一个三输入节点。若中间结果还要供别处使用，跨过它重组就可能重复计算，`-T` 用来限制这部分开销。

普通逻辑网络的节点可以有多个扇入，并以局部布尔函数描述。换成 SOP 后，每个乘积项对应一个立方体。

## 参数

```text
multi [-TF <num>] [-msfch]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-T <num>` | AIG 节点复制阈值 | 1 |
| `-F <num>` | 重新划分节点后的最大扇入数 | 20 |
| `-m` | 创建多输入与图 | 是 |
| `-c` | 通过重新划分节点生成 CNF | 否 |
| `-s` | 构造简单 AIG，跳过重新划分节点 | 否 |
| `-f` | 构造基于因式割的网络 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

先检查节点函数表示。转成 SOP 时，少量输入也可能展开成大量乘积项。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L117) · [`Abc_CommandMulti`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L449)

处理函数中出现的符号 · [`Abc_NtkMulti`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L457)

[`sop`](sop.md) · [`strash`](strash.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [术语表](../glossary.md)
