# `&lutabsorb`

[English](../../en/commands/gia-lutabsorb.md)

尝试把共享 LUT 的函数并入所有使用它的下游 LUT。只有每个合并结果都能装进目标宽度时才可删除该共享节点。

![共享 LUT → 检查每个下游合并结果 → 全部装得下才吸收 · b 只计一次。展开后这个使用者能装入四输入 LUT，其他使用者也要分别满足限制。](../figures/gia-lutabsorb.svg)

## 何时用

本例先把电路映射到查找表（LUT），再使用映射结果。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md) → [`&if`](gia-if.md)

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&if -K 4
&lutabsorb -K 4
&ps
```

输出示例

```text
lutabsorb: K=4 M=8 R=1  LUTs 7 -> 7 (-0)
pilot    : i/o =     10/      3  and =      22  lev =    7 (   5.33)  mem = 0.00 MB
Mapping (K=4)  :  lut =      7  edge =      24  lev =    3 (2.00)  mem = 0.00 MB
```

## 工作原理

例如共享节点 t 依赖 a、b，使用 t 的 LUT 还依赖 b、c、d。展开并去重后只有 a、b、c、d 四个输入，这个分支能装入四输入 LUT。

一个 K 输入 LUT 能实现至多依赖 K 个叶节点的函数。映射时选择一组局部函数，覆盖输出所需的逻辑。

## 参数

```text
&lutabsorb [-KMR <num>] [-vh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-K <num>` | 吸收后的最大 LUT 输入数（2 ≤ num ≤ 32） | 4 |
| `-M <num>` | 候选 LUT 的最大扇出数 | 8 |
| `-R <num>` | 执行轮数 | 1 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

固定 K 和输入网络，再对比 LUT 数与层数。多用几张表有时能缩短关键路径。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L129) · [`Abc_CommandAbc9LutAbsorb`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L5712)

处理函数中出现的符号 · [`Gia_ManLutAbsorb`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L5714) · [`Abc_MinInt`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L5718) · [`Gia_ManHasMapping`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L5782) · [`Gia_ManLutSizeMax`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L5792) · [`Gia_ManLutNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L5796)

[`if`](if.md) · [`&if`](gia-if.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
