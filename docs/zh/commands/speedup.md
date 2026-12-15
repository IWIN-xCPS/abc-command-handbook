# `speedup`

[English](../../en/commands/speedup.md)

在 LUT 网络的关键路径附近引入等价候选，生成可供重新映射的选择 AIG。重映射后再判断延迟收益。

![LUT 关键路径 → 添加等价备选结构 → 重新映射后比较延迟](../figures/speedup.svg)

## 何时用

本例使用普通工作区中已映射到查找表的网络。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`if`](if.md)

## 快速上手

```abc
read examples/pilot.blif
strash
if -K 4
speedup
print_stats
```

输出示例

```text
pilot                         : i/o =   10/    3  lat =    0  and =     25 (choice = 1)  lev =  7
```

## 工作原理

示例 `choice = 1` 表明生成了一处结构选择。此时 `lev = 7` 描述候选 AIG，要与原始的三层 LUT 网络比较，应先按相同的 `-K 4` 重新映射。

结构选择把功能相同的不同子图保留在同一个等价类中，让后续映射器拥有更多实现候选。

## 参数

```text
speedup [-PN <num>] [-lvwh]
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

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L99) · [`Abc_CommandSpeedup`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L160)

处理函数中出现的符号 · [`Abc_NtkSpeedup`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L169)

[`dch`](dch.md) · [`&dch`](gia-dch.md) · [`if`](if.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
