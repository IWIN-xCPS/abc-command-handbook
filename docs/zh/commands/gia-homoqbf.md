# `&homoqbf`

[English](../../en/commands/gia-homoqbf.md)

用指定数量和大小的 LUT 构造编码问题的 QBF 比较电路，供后续量化求解。

![LUT 数量与宽度 → 编码候选函数 → 供求解的 QBF 比较电路](../figures/gia-homoqbf.svg)

## 何时用

想用量化求解器检查给定 LUT 资源能否完成编码时使用。

## 快速上手

```abc
&homoqbf -K 2 -N 2
&ps
```

输出示例

```text
Generated QBF miter with 8 parameters, 4 functional variables, and 113 AIG nodes.
homoqbf  : i/o =     12/      1  and =     113  lev =   14 (  14.00)  mem = 0.00 MB
```

## 工作原理

`-K 2 -N 2` 的两个 LUT 各有 4 个真值表参数。报告中的 8 个参数与 4 个函数变量合计正好对应 12 个主输入。

生成器用尺寸或结构参数构造测试对象。固定输入参数有助于把后续算法的差异与样本变化分开。

## 参数

```text
&homoqbf [-KN num] [-vh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-K num` | LUT 大小 | 2 |
| `-N num` | LUT 数量 | 3 |
| `-v` | **不生效**。不改变输出的详细程度。 | — |
| `-h` | 显示命令用法 | — |

## 易错点

先用小规模参数，确认输出是内存对象还是磁盘文件，并检查覆盖风险。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L92) · [`Abc_CommandAbc9HomoQbf`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L2090)

处理函数中出现的符号 · [`Gia_Gen2CreateMiter`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L2092)

[`read`](read.md) · [`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [术语表](../glossary.md)
