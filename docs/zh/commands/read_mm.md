# `read_mm`

[English](../../en/commands/read_mm.md)

从映射文件恢复普通网络，同时清除之前的验证状态。

![映射文件 → 恢复普通网络 → 清除旧求解状态](../figures/read_mm.svg)

## 何时用

示例准备步骤 · [`read_genlib`](read_genlib.md) → [`read`](read.md) → [`strash`](strash.md) → [`map`](map.md) → [`write_mm`](write_mm.md)

## 快速上手

```abc
read_genlib examples/mapping/teaching.genlib
read examples/pilot.blif
strash
map
write_mm cells.mm
read_mm cells.mm
print_stats
```

生成文件 · `cells.mm`

输出示例

```text
mapped                        : i/o =   10/    3  lat =    0  nd =    13  edge =     28  area =20.00  delay = 4.90  lev = 4
```

## 工作原理

本例读回的映射网络有 13 个节点。若走 `&read_mm` 路径，看到的是转换后的图统计。

标准单元库把布尔函数关联到具体门及其面积和时序模型。可用门型和输入极性会影响可行匹配。

## 参数

```text
read_mm [-h] <file>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-h` | 显示命令摘要 | — |

## 易错点

先确认所需的库格式和驱动条件。同一网表使用不同库得到的面积与延时不能直接比较。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L146) · [`IoCommandReadMM`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L2085)

[`read_genlib`](read_genlib.md) · [`map`](map.md) · [`unmap`](unmap.md) · [`read`](read.md) · [`strash`](strash.md) · [`write_mm`](write_mm.md) · [术语表](../glossary.md)
