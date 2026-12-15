# `&equiv`

[English](../../en/commands/gia-equiv.md)

按仿真响应把可能等价的信号分组。相同样本响应仍需后续证明才能安全合并。

![仿真三个节点 → 按相同签名分组 → 剩余候选还需证明 · 某一位不同即可排除 w。u 和 v 的样本相同，只能列为候选，还需证明。](../figures/gia-equiv.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&equiv -v
&ps
```

输出示例

```text
cst =      20  cls =      0  lit =      20  unused =      10  proof =     0
cst =       0  cls =      1  lit =       2  unused =      27  proof =     0
cst =       0  cls =      0  lit =       0  unused =      30  proof =     0
…
pilot    : i/o =     10/      3  and =      20  lev =    7 (   5.33)  mem = 0.00 MB
cst =       0  cls =      0  lit =       0  unused =      30  proof =     0
```

## 工作原理

开始的 `cst = 20` 只是暂时归入常量类的信号数。新样本把它们逐个区分开来，最后 `cst = 0`、`cls = 0` 表示没有留下候选类。

结构选择把功能相同的不同子图保留在同一个等价类中，让后续映射器拥有更多实现候选。

## 参数

```text
&equiv [-WFRST num] [-smdvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-W num` | 仿真使用的字数 | 31 |
| `-F num` | 仿真的时帧数 | 100 |
| `-R num` | 最大仿真轮数 | 20 |
| `-S num` | 连续未能细化多少轮后停止 | 3 |
| `-T num` | 近似运行时限（秒） | 0 |
| `-s` | 切换时序仿真与组合仿真 | 否 |
| `-m` | 切换比较电路（miter）与一般电路模式 | circuit |
| `-d` | 切换是否用两个主输出代替异或 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

候选会增加图中节点。以相同映射参数比较最终面积和深度，并检查中间步骤是否保留选择。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L125) · [`Abc_CommandAbc9Equiv`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L2228)

处理函数中出现的符号 · [`Cec_ManSimSetDefaultParams`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L2232) · [`Cec_ManSimulation`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L2316)

[`dch`](dch.md) · [`&dch`](gia-dch.md) · [`if`](if.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
