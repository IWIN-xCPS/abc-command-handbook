# `&if4`

[English](../../en/commands/gia-if4.md)

映射时额外考虑共享控制函数与算术结构。可与 `&if3` 对照，观察多路选择和算术逻辑是否减少了 LUT 用量。

![共享控制与加法逻辑 → 考虑专用覆盖方案 → 查看 LUT 数量](../figures/gia-if4.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&if4 -K 4
&ps
```

输出示例

```text
pilot    : i/o =     10/      3  and =      25  lev =    5 (   4.00)  mem = 0.00 MB
Mapping (K=4)  :  lut =      7  edge =      24  lev =    2 (1.67)  mem = 0.00 MB
```

## 工作原理

示例与 `&if3 -K 4` 都得到 7 个 LUT、24 条输入边和 2 层。底层与图的平均深度有变化，在这三项覆盖指标上却看不出收益。

一个 K 输入 LUT 能实现至多依赖 K 个叶节点的函数。映射时选择一组局部函数，覆盖输出所需的逻辑。

## 参数

```text
&if4 [-KCFARE <num>] [-D float] [-madrsbpvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-K <num>` | 帮助记录 · 最大 LUT 输入数（2 至 6） | 6 |
| `-C <num>` | 帮助记录 · 每节点割数上限（1 至 32） | 8 |
| `-F <num>` | 帮助记录 · 面积流轮数 | 2 |
| `-A <num>` | 帮助记录 · 精确面积恢复轮数 | 1 |
| `-R <num>` | 帮助记录 · 额外的共享恢复轮数 | 0 |
| `-E <num>` | 帮助记录 · 打包覆盖的最大重映射次数（0 表示关闭） | auto |
| `-D float` | 帮助记录 · 映射延迟约束 | best found |
| `-m` | 帮助记录 · 切换真值表割和支持集最小化 | 是 |
| `-a` | 帮助记录 · 切换仅优化面积的映射模式 | 否 |
| `-d` | 帮助记录 · 切换保留延迟优先的备选方案 | 是 |
| `-r` | 帮助记录 · 切换反向精确面积恢复 | 是 |
| `-s` | 帮助记录 · 切换综合备选实现 | 是 |
| `-b` | 帮助记录 · 切换结合 6 输入 LUT 打包的算术匹配 | 是 |
| `-p` | 帮助记录 · 切换 LUT 网络再综合 | 是 |
| `-v` | 帮助记录 · 切换详细输出 | 否 |
| `-h` | 帮助记录 · 显示命令用法 | — |

## 易错点

固定 K 和输入网络，再对比 LUT 数与层数。多用几张表有时能缩短关键路径。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L118) · [`Abc_CommandAbc9If4`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L4072)

处理函数中出现的符号 · [`Abc_CommandAbc9If3Int`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L4074)

[`if`](if.md) · [`&if`](gia-if.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
