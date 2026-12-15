# `gen`

[English](../../en/commands/gen.md)

按指定规模生成规则测试电路，例如串行进位加法器、乘法器或排序网络。

![位宽与电路类型 → 生成规则结构 → 加法器、乘法器或排序器](../figures/gen.svg)

## 何时用

需要一个规模可调、方便比较优化前后差异的电路时使用。

## 快速上手

```abc
gen -a -N 4 adder.blif
print_stats
```

生成文件 · `adder.blif`

输出示例

```text
Hierarchy reader flattened 4 instances of logic boxes and left 0 black boxes.
ADD4                          : i/o =    8/    5  lat =    0  nd =    29  edge =     56  cube =    28  lev = 10
```

## 工作原理

两个四位操作数各需四根输入线，最大和为 30，需五位表示。示例的 `i/o = 8/5` 与此一致。

生成器用尺寸或结构参数构造测试对象。固定输入参数有助于把后续算法的差异与样本变化分开。

## 参数

```text
gen [-NAKL num] [-atsembfnrgvh] <file>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-N num` | 变量数 | 8 |
| `-A num` | 加法树的操作数个数 | 8 |
| `-K num` | LUT 的输入数，配合 -f 使用 | -1 |
| `-L num` | LUT 的数量，配合 -f 使用 | -1 |
| `-a` | 生成串行进位加法器 | 否 |
| `-t` | 生成加法树 | 否 |
| `-s` | 生成排序电路 | 否 |
| `-e` | 生成网格电路 | 否 |
| `-m` | 生成乘法器 | 否 |
| `-b` | 生成有符号 Booth 乘法器 | 否 |
| `-f` | 生成基于 LUT 的 FPGA 结构 | 否 |
| `-n` | 生成独热条件 | 否 |
| `-r` | 生成随机单输出函数 | 否 |
| `-g` | 生成图结构 | 否 |
| `-v` | 打印详细信息 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

先用小规模参数，确认输出是内存对象还是磁盘文件，并检查覆盖风险。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L72) · [`Abc_CommandGen`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L410)

处理函数中出现的符号 · [`Abc_GenAdder`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L431) · [`Abc_GenSorter`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L432) · [`Abc_GenMesh`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L433) · [`Abc_GenMulti`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L434) · [`Abc_GenBooth`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L435)

[`read`](read.md) · [`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [术语表](../glossary.md)
