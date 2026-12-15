# `&cuts`

[English](../../en/commands/gia-cuts.md)

枚举各节点的小割，分别限制每个割的叶数和每个节点保留的割数。可同时计算局部真值表。

![根 r 的子节点为 u 和 v → 两个叶子的割 → 四个叶子的割 · 到达 r 的每条路径都经过割。绿色叶集分别为 {u,v} 和 {a,b,c,d}。K 限制叶数，C 限制每个节点保留的割数。](../figures/gia-cuts.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&cuts -K 4 -C 8 -v
```

## 工作原理

例中每个割最多有 4 个叶子，每个节点最多保留 8 个割。详细输出默认开启，示例中的 `-v` 反而将其关闭，去掉它就能看到统计。

输入输出、逻辑节点和层数描述不同维度。先确认电路表示，再选择要比较的字段。

## 参数

```text
&cuts [-KC num] [-tdbvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-K num` | 最大叶子数（2 ≤ num ≤ 14） | 6 |
| `-C num` | 每个节点的最大割数（2 ≤ num ≤ 256） | 16 |
| `-t` | 切换是否计算真值表并最小化割 | 是 |
| `-d` | 切换是否将割导出到文本文件 | 否 |
| `-b` | 源码 · 切换二进制转储 | — |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

`and` 数与映射后的 `nd` 数口径不同。结构统计也无法证明功能等价。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L174) · [`Abc_CommandAbc9Cuts`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L5682)

处理函数中出现的符号 · [`Gia_ManComputeCutsCore`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L5684)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`print_level`](print_level.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
