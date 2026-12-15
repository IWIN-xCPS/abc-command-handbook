# `powerdown`

[English](../../en/commands/powerdown.md)

依据翻转概率和关键路径范围，把 LUT 网络转成包含低活动率候选结构的 AIG，供后续映射评估。

![高翻转率的 LUT 连线 → 添加低活动率备选结构 → 重新映射后评估功耗](../figures/powerdown.svg)

## 何时用

本例使用普通工作区中已映射到查找表的网络。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`if`](if.md)

## 快速上手

```abc
read examples/pilot.blif
strash
if -K 4
powerdown
print_stats
```

输出示例

```text
pilot                         : i/o =   10/    3  lat =    0  and =     20  lev =  7
```

## 工作原理

`-P` 划定哪些高翻转率连线值得考虑。示例返回的 `and = 20` 是候选图规模，要评价开关活动还需在相同输入概率下重新映射和测量。

结构选择把功能相同的不同子图保留在同一个等价类中，让后续映射器拥有更多实现候选。

## 参数

```text
powerdown [-PN <num>] [-vwh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-P <num>` | 界定功耗关键边的翻转概率差 | 10% |
| `-N <num>` | 重综合关键路径的最大度数，取 1 到 5 | 2 |
| `-l` | 源码 · 切换 LUT 库选项 | — |
| `-v` | 切换优化摘要输出 | 否 |
| `-w` | 切换各节点的详细统计 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

候选会增加图中节点。以相同映射参数比较最终面积和深度，并检查中间步骤是否保留选择。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L77) · [`Abc_CommandPowerdown`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L539)

处理函数中出现的符号 · [`Abc_NtkPowerdown`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L548)

[`dch`](dch.md) · [`&dch`](gia-dch.md) · [`if`](if.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
