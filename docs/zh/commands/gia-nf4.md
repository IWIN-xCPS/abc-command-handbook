# `&nf4`

[English](../../en/commands/gia-nf4.md)

面向单输出单元映射。割宽至少为 5 时可考虑同一信号连接多个引脚，六输入时还可匹配算术逻辑。

![单输出标准单元 → K ≥ 5 时尝试重复接线 → 匹配更宽的割](../figures/gia-nf4.svg)

## 何时用

示例准备步骤 · [`read_genlib`](read_genlib.md) → [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read_genlib examples/mapping/teaching.genlib
read examples/pilot.blif
strash
&get
&nf4
&put
print_stats
```

输出示例

```text
pilot                         : i/o =   10/    3  lat =    0  nd =    15  edge =     30  area =21.00  delay = 4.70  lev = 6
```

## 工作原理

本例有 6 层，较 `&nf2` 多一层，估计延迟却从 4.90 降至 4.70。不同单元的引脚延迟各异，单看层数可能把快慢排反。

标准单元库把布尔函数关联到具体门及其面积和时序模型。可用门型和输入极性会影响可行匹配。

## 参数

```text
&nf4 [-KCFAR <num>] [-D float] [-abpvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-K <num>` | 帮助记录 · 最大割大小（2 至 6） | 6 |
| `-C <num>` | 帮助记录 · 最多保留的割数（2 至 127） | 48 |
| `-F <num>` | 帮助记录 · 延迟和面积流优化轮数（至少 1 轮） | 3 |
| `-A <num>` | 帮助记录 · 精确面积恢复轮数 | 2 |
| `-R <num>` | 帮助记录 · 单元恢复轮数（至少 2 轮时允许双单元分解） | 2 |
| `-D float` | 帮助记录 · 映射延迟约束 | best found |
| `-a` | 帮助记录 · 切换仅优化面积的映射模式 | 否 |
| `-b` | 帮助记录 · 切换 K = 6 时的算术匹配 | 是 |
| `-p` | 帮助记录 · 切换匹配引脚排列 | 否 |
| `-v` | 帮助记录 · 切换详细输出 | 否 |
| `-h` | 帮助记录 · 显示命令用法 | — |

## 易错点

先确认所需的库格式和驱动条件。同一网表使用不同库得到的面积与延时不能直接比较。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L92) · [`Abc_CommandAbc9Nf4`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L2130)

处理函数中出现的符号 · [`Abc_CommandAbc9Nf3Int`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L2132)

[`read_genlib`](read_genlib.md) · [`map`](map.md) · [`unmap`](unmap.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
