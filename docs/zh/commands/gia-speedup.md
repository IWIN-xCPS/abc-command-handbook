# `&speedup`

[English](../../en/commands/gia-speedup.md)

从 LUT 映射识别关键路径并产生可选 AIG 结构。本例需先 &put 再 &get -s，才能将选择信息交给 &if。

![映射后的关键路径 → 构建备选与反图逻辑锥 → 将选择传递给重新映射](../figures/gia-speedup.svg)

## 何时用

本例先把电路映射到查找表（LUT），再使用映射结果。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md) → [`&if`](gia-if.md)

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&if -K 4
&speedup
&put
&get -s
&if -K 4
&ps
```

输出示例

```text
Warning: Transforming AIG with 1 choice nodes.
pilot    : i/o =     10/      3  and =      22  lev =    5 (   4.67)  mem = 0.00 MB
Mapping (K=4)  :  lut =      7  edge =      24  lev =    2 (1.67)  mem = 0.00 MB
```

## 工作原理

本例产生了一个选择节点。用 `&put` 再 `&get -s` 衔接后续流程，留意转换时的选择提示。

结构选择把功能相同的不同子图保留在同一个等价类中，让后续映射器拥有更多实现候选。

## 参数

```text
&speedup [-P num] [-N num] [-lvwh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-P <num>` | 库延迟模型中界定关键路径的延迟差 | 5% |
| `-N <num>` | 重综合关键路径的最大度数，取 1 到 5 | 2 |
| `-l` | 在单位延迟与 LUT 库延迟之间切换 | unit |
| `-v` | 切换优化摘要输出 | 否 |
| `-w` | 切换各节点的详细统计 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

候选会增加图中节点。以相同映射参数比较最终面积和深度，并检查中间步骤是否保留选择。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L139) · [`Abc_CommandAbc9Speedup`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L3823)

处理函数中出现的符号 · [`Gia_ManHasMapping`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L3885) · [`Gia_ManSpeedup`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L3891)

[`dch`](dch.md) · [`&dch`](gia-dch.md) · [`if`](if.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [`&if`](gia-if.md) · [术语表](../glossary.md)
