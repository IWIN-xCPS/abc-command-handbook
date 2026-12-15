# `&nf2`

[English](../../en/commands/gia-nf2.md)

按库中可匹配的标准单元引导候选选择。`-t` 还会预处理接常量或重复接线的引脚。

![库中的可用单元 → 用 -t 预处理绑脚 → 匹配候选引脚接法](../figures/gia-nf2.svg)

## 何时用

示例准备步骤 · [`read_genlib`](read_genlib.md) → [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read_genlib examples/mapping/teaching.genlib
read examples/pilot.blif
strash
&get
&nf2
&put
print_stats
```

输出示例

```text
pilot                         : i/o =   10/    3  lat =    0  nd =    15  edge =     31  area =21.50  delay = 4.90  lev = 5
```

## 工作原理

示例中 15 个单元的面积合计 21.50。比较其他映射结果时保留同一份库，因为每种门的面积权重都来自库表。

标准单元库把布尔函数关联到具体门及其面积和时序模型。可用门型和输入极性会影响可行匹配。

## 参数

```text
&nf2 [-KCFAR num] [-D float] [-apqtvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-K num` | 最大割大小（2 ≤ num ≤ 6） | 6 |
| `-C num` | 最多保留的割数（2 ≤ num ≤ 127） | 127 |
| `-F num` | 延迟和面积流优化轮数 | 1 |
| `-A num` | 精确面积恢复迭代次数 | 1 |
| `-R num` | NF2 映射后的 NF3 单元恢复轮数上限（0 至 1000） | 0 |
| `-D float` | 设置映射延迟约束 | best found |
| `-a` | 切换仅优化面积的映射模式（忽略延迟约束） | 否 |
| `-p` | 切换引脚排列 | 否 |
| `-q` | 切换快速匹配 | 否 |
| `-t` | 切换预处理库中接常量或重复连接的引脚 | 否 |
| `-v` | 切换详细信息输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

先确认所需的库格式和驱动条件。同一网表使用不同库得到的面积与延时不能直接比较。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L90) · [`Abc_CommandAbc9Nf2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L1891)

处理函数中出现的符号 · [`Nf2_ManSetDefaultPars`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L1899) · [`Nf2_ManPerformMappingTied`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L1954) · [`Nf2_ManPerformMapping`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L1954) · [`Nf3_ManRecoverTimed`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L1962)

[`read_genlib`](read_genlib.md) · [`map`](map.md) · [`unmap`](unmap.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
