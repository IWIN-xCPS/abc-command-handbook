# `dsd`

[English](../../en/commands/dsd.md)

用不相交支撑分解把输出函数拆成依赖不同输入组的子函数。局部模式要求逻辑 BDD 网络。

![f = (a∧b) ∨ (c∧d) → 互不相交的两组输入 → 对子函数结果取或 · 两个子函数不共享变量。正是两组输入互不相交，才构成不交支撑分解。](../figures/dsd.svg)

## 何时用

本例在普通工作区的与反相图（AIG）上操作。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md)

## 快速上手

```abc
read examples/pilot.blif
strash
dsd
print_stats
```

输出示例

```text
pilot                         : i/o =   10/    3  lat =    0  nd =     5  edge =     19  bdd  =    21  lev = 2
```

## 工作原理

相同输入经 `collapse` 得到三个单层节点，经全局分解得到五个节点、两层。增加中间节点可以把较大的输出函数拆成小函数。

不相交支持分解尝试把函数拆成依赖互不重叠的输入集合的子函数。不能继续拆分的部分可能保留为整体。

## 参数

```text
dsd [-grvpsh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-g` | 切换对全局函数或局部函数做不相交支撑分解（DSD） | global |
| `-r` | 切换递归 DSD/MUX 分解与简单 DSD | simple DSD |
| `-v` | 打印 DSD 统计与运行时间 | 否 |
| `-p` | 将 DSD 结构打印到标准输出 | 否 |
| `-s` | 打印 DSD 结构时缩写主输入名 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

先核对支持集和变量顺序。不同结构表示仍可能实现同一函数。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L123) · [`Abc_CommandDisjoint`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L1306)

处理函数中出现的符号 · [`Abc_NtkDsdGlobal`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L1311) · [`Abc_NtkDsdLocal`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L1312) · [`Abc_NtkStrash`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L1361)

[`print_dsd`](print_dsd.md) · [`read_truth`](read_truth.md) · [`strash`](strash.md) · [`read`](read.md) · [术语表](../glossary.md)
