# `read_plamo`

[English](../../en/commands/read_plamo.md)

读取多输出 PLA，利用共同的输入乘积项处理多个输出。

![三个输入立方 → 一行同时驱动两个输出 → 四个输出文字 · 统计两列输出里 1 的个数。立方 11 贡献两个，10 和 01 各贡献一个。](../figures/read_plamo.svg)

## 何时用

多组输出共用一批输入条件时，用它读入 PLA 以保留这些共享关系。

## 快速上手

```abc
read_plamo examples/lab/logic.pla
print_stats
```

输出示例

```text
Total = 3. Reduced 0 equal and 0 contained cubes. Output lits: 4 -> 4.   Time =     0.00 sec
examples/lab/logic.pla        : i/o =    2/    2  lat =    0  nd =     2  edge =      4  cube =     4  lev = 1
```

## 工作原理

观察相同项和包含项的消减计数。示例三项均保留，输出文字数仍为 4。

PLA 用输入立方体和输出掩码描述两级逻辑。一个含无关位的立方体可覆盖多个最小项。

## 参数

```text
read_plamo [-mvh] <file>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-m` | 切换合并输出相同且距离为 1 的立方体 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令摘要 | — |

## 易错点

区分输入中的自由位与输出无关集，核对文件声明的集合类型和输出相位。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L136) · [`IoCommandReadPlaMo`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L1431)

处理函数中出现的符号 · [`Mop_ManTest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L1433)

[`read_pla`](read_pla.md) · [`sop`](sop.md) · [`print_stats`](print_stats.md) · [术语表](../glossary.md)
