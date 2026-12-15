# `&fx`

[English](../../en/commands/gia-fx.md)

在 LUT 映射后的 GIA 中用经典快速提取算法寻找共用因子。未映射时先运行 `&if`。

![两个乘积项 → 提取公共因子 ab → 两项都复用 u · 提取 u = ab 可避免重复计算同一项。两个使用者仍需各自完成最后一步运算。](../figures/gia-fx.svg)

## 何时用

本例先把电路映射到查找表（LUT），再使用映射结果。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md) → [`&if`](gia-if.md)

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&if -K 4
&fx
&ps
```

输出示例

```text
pilot    : i/o =     10/      3  and =      20  lev =    5 (   4.33)  mem = 0.00 MB
```

## 工作原理

若两个积项 `abc`、`abd` 共用 `ab`，可将 `ab` 提出供两处引用。`-M` 限制可提取因子的文字数，`-N` 限制提取的因子个数。

一个 K 输入 LUT 能实现至多依赖 K 个叶节点的函数。映射时选择一组局部函数，覆盖输出所需的逻辑。

## 参数

```text
&fx [-NM <num>] [-vh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-N <num>` | 本次运行最多提取的除子数 | 1000000 |
| `-M <num>` | 待提取除子的文字数上限 | 0 |
| `-r` | 计算不可冗余积之和（ISOP）时反转变量顺序 | 否 |
| `-v` | 打印详细信息 | 否 |
| `-w` | 切换附加信息输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

固定 K 和输入网络，再对比 LUT 数与层数。多用几张表有时能缩短关键路径。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L159) · [`Abc_CommandAbc9Fx`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L4195)

处理函数中出现的符号 · [`Abc_CommandAbc9Shrink`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L4249) · [`Gia_ManHasMapping`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L4252) · [`Gia_ManPerformFx`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L4257)

[`if`](if.md) · [`&if`](gia-if.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
