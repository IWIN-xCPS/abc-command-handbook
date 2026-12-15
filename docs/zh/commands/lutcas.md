# `lutcas`

[English](../../en/commands/lutcas.md)

把已映射的 LUT 组织成级联，按逻辑延迟和直连代价选择路径。现有节点的扇入不能超过指定容量。

![已映射的 LUT → 估算直连延迟 → 构造 LUT 级联 · 即使逻辑层数不变，LUT 之间的直连也能降低模型估算的延迟。](../figures/lutcas.svg)

## 何时用

本例使用普通工作区中已映射到查找表的网络。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`if`](if.md)

## 快速上手

```abc
read examples/pilot.blif
strash
if -K 4
lutcas -K 4 -M 2 -I 1
print_stats
```

输出示例

```text
Delay reduction 150 -> 110 (-26.67 %) is found after iter 0 with 2 edges (8.33 %). Time =     0.00 sec
Cascades: 3=1
pilot                         : i/o =   10/    3  lat =    0  nd =     7  edge =     24  aig  =    22  lev = 3
```

## 工作原理

示例选中两条直连边，模型延迟从 150 降到 110，`lev` 仍为 3。延迟变化来自连接代价，LUT 层数可以保持不变。

一个 K 输入 LUT 能实现至多依赖 K 个叶节点的函数。映射时选择一组局部函数，覆盖输出所需的逻辑。

## 参数

```text
lutcas [-KMISLWD <num>] [-vh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-K <num>` | 每个 LUT 的输入数 | 6 |
| `-M <num>` | 每条级联最多包含的 LUT 数 | 8 |
| `-I <num>` | 搜索解时的迭代次数 | 1000 |
| `-S <num>` | 随机化候选解使用的种子 | 0 |
| `-L <num>` | LUT 固有延迟 | 10 |
| `-W <num>` | 可编程布线延迟 | 30 |
| `-D <num>` | 固定直连线延迟 | 3 |
| `-f` | 源码 · 选项串包含此字母，未见对应操作分支，避免使用 | — |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

固定 K 和输入网络，再对比 LUT 数与层数。多用几张表有时能缩短关键路径。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L100) · [`Abc_CommandLutCas`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L1052)

处理函数中出现的符号 · [`Abc_NtkLutCascadeMap`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L1054) · [`Abc_NtkGetFaninMax`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L1160)

[`if`](if.md) · [`&if`](gia-if.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
