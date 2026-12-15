# `amap`

[English](../../en/commands/amap.md)

用 AMAP 引擎选择标准单元，默认偏向面积。可以调节面积与延迟权衡并单独控制异或和多路器匹配。

![枚举候选割 → 比较能匹配的单元 → pilot 的 AMAP 结果 · 总面积是所选单元的面积之和。同一教学库下，amap 的 14 个单元总面积为 22.00，emap 的 15 个单元反而只需 21.00。](../figures/amap.svg)

## 何时用

示例准备步骤 · [`read_genlib`](read_genlib.md) → [`read`](read.md) → [`strash`](strash.md)

## 快速上手

```abc
read_genlib examples/mapping/teaching.genlib
read examples/pilot.blif
strash
amap
print_stats
```

输出示例

```text
pilot                         : i/o =   10/    3  lat =    0  nd =    14  edge =     30  area =22.00  delay = 4.90  lev = 5
```

## 工作原理

在教学库上，`amap` 用 14 个节点、面积 22.00，`emap` 用 15 个节点、面积 21.00。门的面积权重不同，少用一个门仍可能占用更多面积。

标准单元库把布尔函数关联到具体门及其面积和时序模型。可用门型和输入极性会影响可行匹配。

## 参数

```text
amap [-FAC <num>] [-EQ <float>] [-mxisvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-F num` | 面积流迭代次数 | 1 |
| `-A num` | 精确面积迭代次数 | 4 |
| `-C num` | 单个节点的最大割数 | 500 |
| `-E float` | 设置比较候选优劣时的容差 ε | 0.001000 |
| `-Q float` | 面积与延迟的偏好比例 | 0.00 (area-only) |
| `-m` | 切换多路器匹配 | 否 |
| `-x` | 切换异或匹配 | 是 |
| `-i` | 切换假设反相器代价为零 | 否 |
| `-s` | 切换映射后的清扫 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

先确认所需的库格式和驱动条件。同一网表使用不同库得到的面积与延时不能直接比较。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L80) · [`Abc_CommandAmap`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L981)

处理函数中出现的符号 · [`Abc_NtkDarAmap`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L987) · [`Abc_NtkFraigSweep`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L988) · [`Amap_ManSetDefaultParams`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L993) · [`Abc_NtkStrash`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L1084) · [`Abc_NtkBalance`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L1090)

[`read_genlib`](read_genlib.md) · [`map`](map.md) · [`unmap`](unmap.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
