# `lutresyn`

[English](../../en/commands/lutresyn.md)

重新实现内部节点没有外部用户的 LUT 锥，尝试用更少 LUT 实现相同函数。

![可删除的 LUT 锥 → 重综合逻辑锥函数 → 比较 LUT 开销](../figures/lutresyn.svg)

## 何时用

本例使用普通工作区中已映射到查找表的网络。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`if`](if.md)

## 快速上手

```abc
read examples/pilot.blif
strash
if -K 4
lutresyn -K 4
print_stats
```

输出示例

```text
pilot                         : i/o =   10/    3  lat =    0  nd =     7  edge =     24  aig  =    22  lev = 3
```

## 工作原理

`-M 2` 限制每个锥最多用两个 LUT 重建。若原锥有三个都可删除的 LUT，改用两个就能净省一个，仍被外部引用的节点不能算作节省。

一个 K 输入 LUT 能实现至多依赖 K 个叶节点的函数。映射时选择一组局部函数，覆盖输出所需的逻辑。

## 参数

```text
lutresyn [-KRLMQ num] [-vh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-K num` | 最大 LUT 大小，范围 2–6 | 6 |
| `-R num` | 执行轮数 | 1 |
| `-L num` | 允许增加的逻辑层数 | 0 |
| `-M num` | 每个逻辑锥最多生成的 LUT 数量，范围 1–2 | 2 |
| `-Q num` | 可吸收且在最大无扇出锥外仍有用户的节点数量上限 | 0 |
| `-v` | 切换详细信息输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

固定 K 和输入网络，再对比 LUT 数与层数。多用几张表有时能缩短关键路径。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L93) · [`Abc_CommandLutResyn`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L268)

处理函数中出现的符号 · [`Abc_NtkToAig`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L363) · [`Abc_NtkGetFaninMax`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L371) · [`Abc_NtkLutResyn`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L374)

[`if`](if.md) · [`&if`](gia-if.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
