# `&nf3`

[English](../../en/commands/gia-nf3.md)

在标准单元映射后按结构回收面积。`-R` 至少为 2 时可尝试把局部逻辑分解为两个单元。

![标准单元映射 → 用 -R 2 尝试双单元分解 → 按结构回收面积 · 与同库的 &nf2 相比，本例延迟下降而面积上升。面积恢复是局部目标。](../figures/gia-nf3.svg)

## 何时用

示例准备步骤 · [`read_genlib`](read_genlib.md) → [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read_genlib examples/mapping/teaching.genlib
read examples/pilot.blif
strash
&get
&nf3
&put
print_stats
```

输出示例

```text
pilot                         : i/o =   10/    3  lat =    0  nd =    24  edge =     44  area =25.00  delay = 3.20  lev = 4
```

## 工作原理

与同库的 `&nf2` 相比，本例延迟从 4.90 降至 3.20，面积从 21.50 增至 25.00。若延迟上限是 4，两者中只有后者满足要求。

标准单元库把布尔函数关联到具体门及其面积和时序模型。可用门型和输入极性会影响可行匹配。

## 参数

```text
&nf3 [-KCFAR num] [-D float] [-asvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-K num` | 帮助记录 · 最大割大小（2 ≤ num ≤ 6） | 6 |
| `-C num` | 帮助记录 · 最多保留的割数（2 ≤ num ≤ 127） | 127 |
| `-F num` | 帮助记录 · 延迟和面积流优化的轮数上限 | 8 |
| `-A num` | 帮助记录 · 精确面积恢复轮数上限 | 6 |
| `-R num` | 帮助记录 · 单元恢复轮数（至少 2 轮时允许双单元分解） | 1 |
| `-D float` | 帮助记录 · 设置映射延迟约束 | best found |
| `-a` | 帮助记录 · 切换仅优化面积的映射模式（忽略延迟约束） | 否 |
| `-s` | 帮助记录 · 切换使用构造时已证明等价的结构选择 | 是 |
| `-v` | 帮助记录 · 切换详细信息输出 | 否 |
| `-h` | 帮助记录 · 显示命令用法 | — |

## 易错点

先确认所需的库格式和驱动条件。同一网表使用不同库得到的面积与延时不能直接比较。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L91) · [`Abc_CommandAbc9Nf3`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L2120)

处理函数中出现的符号 · [`Abc_CommandAbc9Nf3Int`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L2122)

[`read_genlib`](read_genlib.md) · [`map`](map.md) · [`unmap`](unmap.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
