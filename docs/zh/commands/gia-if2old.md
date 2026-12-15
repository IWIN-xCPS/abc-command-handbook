# `&if2old`

[English](../../en/commands/gia-if2old.md)

早期的 LUT 映射命令，用于把逻辑划分成查找表。

## 何时用

想试试相近的操作，可以看 [`&if2`](gia-if2.md)。

## 快速上手

这个命令可能导致 ABC 退出，请先保存设计并避免在当前会话试跑。

## 工作原理

`-x` 走标准单元分支，需要 SCL 和 GENLIB 两份库信息。它用六输入割匹配单元，成功后替换普通网络。

一个 K 输入 LUT 能实现至多依赖 K 个叶节点的函数。映射时选择一组局部函数，覆盖输出所需的逻辑。

## 参数

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-K num` | 设置映射的 LUT 宽度 | 6 |
| `-C num` | 优先割数量上限（0 < num < 2^12） | 8 |
| `-D num` | 设置映射延迟约束 | best possible |
| `-t` | 启用与门、异或和多路器混合节点表示 | 否 |
| `-m` | 通过移除无关变量启用割最小化 | 否 |
| `-z` | 切换在映射到 LUT 结构时生成 LUT | 否 |
| `-r` | 切换单轮映射 | 否 |
| `-c` | 切换面向 CNF 计算的映射 | 否 |
| `-u` | 切换面向 AIG 计算的映射 | 否 |
| `-x` | 切换标准单元映射 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-w` | 切换更详细的输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

固定 K 和输入网络，再对比 LUT 数与层数。多用几张表有时能缩短关键路径。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L119) · [`Abc_CommandAbc9If2Old`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L4088)

处理函数中出现的符号 · [`Mpm_ManCellMapping`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L4090) · [`Mpm_ManLutMapping`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L4091) · [`Mpm_ManSetParsDefault`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L4098) · [`Mpm_LibLutSetSimple`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L4210) · [`Mpm_LibLutFree`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L4212)

[`if`](if.md) · [`&if`](gia-if.md) · [`print_stats`](print_stats.md) · [术语表](../glossary.md)
