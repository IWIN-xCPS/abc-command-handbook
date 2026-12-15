# `emap`

[English](../../en/commands/emap.md)

对结构哈希 AIG 做基于 GENLIB 的结构映射，库中存在合适的多输出门时也会考虑它们。

![找出 AIG 结构 → 匹配库中的门 → pilot 的 EMAP 结果 · 与 amap 相比，多用一个单元却省下一个面积单位。尽管 emap 多一层，两者的延迟都是 4.90。](../figures/emap.svg)

## 何时用

示例准备步骤 · [`read_genlib`](read_genlib.md) → [`read`](read.md) → [`strash`](strash.md)

## 快速上手

```abc
read_genlib examples/mapping/teaching.genlib
read examples/pilot.blif
strash
emap
print_stats
```

输出示例

```text
pilot                         : i/o =   10/    3  lat =    0  nd =    15  edge =     30  area =21.00  delay = 4.90  lev = 6
```

## 工作原理

`-v` 报告 `MOG pairs`，表示库里识别出的多输出配对。若该值是 0，切换 `-m` 也不会增加可匹配的门。

标准单元库把布尔函数关联到具体门及其面积和时序模型。可用门型和输入极性会影响可行匹配。

## 参数

```text
emap [-amvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-a` | 切换面积优先模式，该模式不按要求时间剪枝 | 否 |
| `-m` | 切换在有多输出门时使用这些门 | 是 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令摘要 | — |

## 易错点

先确认所需的库格式和驱动条件。同一网表使用不同库得到的面积与延时不能直接比较。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/emap/emap.c#L40) · [`Emap_Command`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/emap/emap.c#L74)

处理函数中出现的符号 · [`Emap_CommandCountMogPairs`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/emap/emap.c#L122) · [`Mio_LibraryReadName`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/emap/emap.c#L126) · [`Mio_LibraryReadGateNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/emap/emap.c#L126) · [`Emap_ManMapAigStructural`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/emap/emap.c#L129)

[`read_genlib`](read_genlib.md) · [`map`](map.md) · [`unmap`](unmap.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
