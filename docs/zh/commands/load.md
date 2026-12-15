# `load`

[English](../../en/commands/load.md)

取回 `save` 选出的最佳映射网络。该槽与普通 `backup` 备份分开。

![save 保留的最佳候选 → 取回映射网络 → 当前映射设计](../figures/load.svg)

## 何时用

示例准备步骤 · [`read_genlib`](read_genlib.md) → [`read`](read.md) → [`strash`](strash.md) → [`map`](map.md) → [`save`](save.md)

## 快速上手

```abc
read_genlib examples/mapping/teaching.genlib
read examples/pilot.blif
strash
map
save
load
print_stats
```

输出示例

```text
Updating the best network (Area =      20.00  Delay =       4.90  Nodes =     13  Level =      4).
pilot                         : i/o =   10/    3  lat =    0  nd =    13  edge =     28  area =20.00  delay = 4.90  lev = 4
```

## 工作原理

示例加载后仍有 13 个节点，面积为 20.00，时延为 4.90。三项都与保存时的最佳记录相符。

普通网络保存在会话中。改变网络的命令可以留下带编号的旧版本，保留范围取决于备份设置。

## 参数

```text
load [-h]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-h` | 显示命令用法 | — |

## 易错点

撤销前先写出关键版本。文件写入以及独立 GIA 工作区的变化不能靠普通网络备份恢复。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L81) · [`Abc_CommandAbcLoad`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L432)

处理函数中出现的符号 · [`Abc_NtkDup`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L453)

[`print_stats`](print_stats.md) · [`undo`](undo.md) · [`recall`](recall.md) · [`read_genlib`](read_genlib.md) · [`read`](read.md) · [`strash`](strash.md) · [`map`](map.md) · [`save`](save.md) · [术语表](../glossary.md)
