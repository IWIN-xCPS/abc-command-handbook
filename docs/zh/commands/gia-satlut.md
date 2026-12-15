# `&satlut`

[English](../../en/commands/gia-satlut.md)

在已有 LUT 覆盖的局部窗口内用 SAT 寻找替代映射，比较重新覆盖后的 LUT 数和层数。

![已映射 LUT 的局部窗口 → 用 SAT 搜索新覆盖 → 比较 LUT 数和深度](../figures/gia-satlut.svg)

## 何时用

本例先把电路映射到查找表（LUT），再使用映射结果。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md) → [`&if`](gia-if.md)

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&if -K 4
&satlut
&ps
```

输出示例

```text
pilot    : i/o =     10/      3  and =      22  lev =    7 (   5.33)  mem = 0.00 MB
Mapping (K=4)  :  lut =      7  edge =      24  lev =    3 (2.00)  mem = 0.00 MB
```

## 工作原理

窗口边界固定输入函数。读结果时区分底层 AIG 的 `and` 与覆盖统计的 `lut`。

一个 K 输入 LUT 能实现至多依赖 K 个叶节点的函数。映射时选择一组局部函数，覆盖输出所需的逻辑。

## 参数

```text
&satlut [-NICDQ num] [-drwvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-N num` | 窗口内 AIG 节点上限，最多 128 个 | 32 |
| `-I num` | 允许改进的窗口数上限 | 0 |
| `-C num` | 冲突数上限 | 100 |
| `-D num` | 用户指定的输出要求到达时间 | 0 |
| `-Q num` | 边数上限 | 0 |
| `-d` | 切换延迟优化 | 否 |
| `-r` | 切换反向搜索 | 否 |
| `-w` | 源码 · 切换更详细的诊断 | — |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

固定 K 和输入网络，再对比 LUT 数与层数。多用几张表有时能缩短关键路径。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L128) · [`Abc_CommandAbc9SatLut`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L5591)

处理函数中出现的符号 · [`Gia_ManLutSat`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L5593) · [`Gia_ManHasMapping`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L5674) · [`Gia_ManLutSizeMax`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L5679)

[`if`](if.md) · [`&if`](gia-if.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
