# `save`

[English](../../en/commands/save.md)

将当前映射设计与已保存候选比较，只在更优时更新记录。用 `-a` 优先考虑面积。

![当前映射设计 → 与已存最佳结果比较 → 仅在更优时替换](../figures/save.svg)

## 何时用

示例准备步骤 · [`read_genlib`](read_genlib.md) → [`read`](read.md) → [`strash`](strash.md) → [`map`](map.md)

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

出现 `Updating the best network` 才表示候选被写入保存槽。示例记录的面积和时延分别为 20.00 和 4.90。

普通网络保存在会话中。改变网络的命令可以留下带编号的旧版本，保留范围取决于备份设置。

## 参数

```text
save [-ah]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-a` | 切换是否优先比较面积 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

撤销前先写出关键版本。文件写入以及独立 GIA 工作区的变化不能靠普通网络备份恢复。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L80) · [`Abc_CommandAbcSave`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L377)

处理函数中出现的符号 · [`Abc_NtkCompareWithBest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L404) · [`Abc_NtkDup`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L410)

[`print_stats`](print_stats.md) · [`undo`](undo.md) · [`recall`](recall.md) · [`read_genlib`](read_genlib.md) · [`read`](read.md) · [`strash`](strash.md) · [`map`](map.md) · [术语表](../glossary.md)
