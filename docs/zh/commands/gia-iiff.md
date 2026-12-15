# `&iiff`

[English](../../en/commands/gia-iiff.md)

用于试验另一种逻辑映射方法的入口。

## 何时用

想试试相近的操作，可以看 [`&if`](gia-if.md)。

## 快速上手

这个入口暂时无法完成上述操作。

## 工作原理

入口在替换当前 GIA 前就报 `Mapping has failed`。要得到可检查的 LUT 覆盖，可在同一张图上运行 `&if` 再用 `&ps` 查看。

一个 K 输入 LUT 能实现至多依赖 K 个叶节点的函数。映射时选择一组局部函数，覆盖输出所需的逻辑。

## 参数

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-K num` | 最大 LUT 输入数 | 8 |
| `-C num` | 最大割数 | 12 |
| `-g` | 切换使用逻辑门 | 否 |
| `-c` | 切换使用单元 | 否 |
| `-l` | 切换使用 LUT | 否 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

固定 K 和输入网络，再对比 LUT 数与层数。多用几张表有时能缩短关键路径。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L115) · [`Abc_CommandAbc9Iiff`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L3745)

处理函数中出现的符号 · [`Gia_ManIiffTest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L3747)

[`if`](if.md) · [`&if`](gia-if.md) · [`print_stats`](print_stats.md) · [术语表](../glossary.md)
