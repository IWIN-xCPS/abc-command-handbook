# `&mfs3`

[English](../../en/commands/gia-mfs3.md)

复用电路 SAT 求解器，在有限的可观察范围内替换 LUT 输入。九至十五输入的 LUT 会保留，超过十五输入时命令拒绝运行。

![局部可观察窗口 → 复用电路 SAT 求解器 → 替换 LUT 输入](../figures/gia-mfs3.svg)

## 何时用

本例先把电路映射到查找表（LUT），再使用映射结果。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md) → [`&if`](gia-if.md)

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&if -K 4
&mfs3
&ps
```

输出示例

```text
pilot    : i/o =     10/      3  and =      22  lev =    7 (   5.33)  mem = 0.00 MB
Mapping (K=4)  :  lut =      7  edge =      24  lev =    3 (2.00)  mem = 0.00 MB
```

## 工作原理

设置 `-W 0` 可禁用可观察性无关项。与默认设置对照，就能检查下游逻辑是否掩盖了原本会阻止替换的差异。

一个 K 输入 LUT 能实现至多依赖 K 个叶节点的函数。映射时选择一组局部函数，覆盖输出所需的逻辑。

## 参数

```text
&mfs3 [-WFDMLCNSR num] [-daesvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-W num` | 按 LUT 层数计算的扇出深度（0 至 32，0 关闭可观察性无关项） | 5 |
| `-F num` | 搜索除子时的扇出上限（0 表示不限） | 30 |
| `-D num` | 枢轴节点最大层数（0 表示不限） | 100 |
| `-M num` | 除子逻辑锥大小上限（0 表示不限） | 2000 |
| `-L num` | 允许增加的 LUT 层数 | 0 |
| `-C num` | 每次尝试支持集时的冲突预算（0 表示不限） | 5000 |
| `-N num` | 最多尝试的枢轴节点数（0 表示全部） | 0 |
| `-S num` | 关心条件表的旁路信号数上限（0 至 8） | 8 |
| `-R num` | 可选面积预处理后的最大清扫轮数（1 至 100） | 1 |
| `-d` | 切换仅移除扇入 | 否 |
| `-a` | 在仅优化面积和同时优化面积与边数之间切换 | area+edges |
| `-e` | 切换为超过 -S 上限的窗口构建关心条件电路 | 否 |
| `-s` | 切换跳过初始面积预处理 | 否 |
| `-v` | 切换统计输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

固定 K 和输入网络，再对比 LUT 数与层数。多用几张表有时能缩短关键路径。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L80) · [`Abc_CommandAbc9Mfs3`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L1289)

处理函数中出现的符号 · [`Sfm_ParSetDefault`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L1294) · [`Gia_ManHasMapping`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L1334) · [`Gia_ManBufNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L1339) · [`Gia_ManHasChoices`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L1339) · [`Gia_ManMuxNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L1340)

[`if`](if.md) · [`&if`](gia-if.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
