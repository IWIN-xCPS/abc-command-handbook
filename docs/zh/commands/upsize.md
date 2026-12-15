# `upsize`

[English](../../en/commands/upsize.md)

针对关键路径有选择地增大门驱动能力，比较调整前后的延迟收益与面积代价。

![关键路径 → 提高选定门的驱动档位 → 比较延迟与面积](../figures/upsize.svg)

## 何时用

示例准备步骤 · [`read_lib`](read_lib.md) → [`read`](read.md) → [`strash`](strash.md) → [`map`](map.md)

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
read_lib cells.lib
read examples/pilot.blif
strash
map
upsize
stime
```

## 工作原理

`-W` 控制哪些接近临界的输出进入搜索，`-R` 控制更新多少关键节点。若最慢路径改进后另一条路径接替它，扩大搜索窗口可同时考虑两条路径。

沿逻辑路径累计延时可以估算到达时间。要求时间与到达时间之差为裕量，负值提示约束未满足。

## 参数

```text
upsize [-IJWRNDGTXB num] [-csdvwh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-I <num>` | 增大单元尺寸的迭代次数 | 1000 |
| `-J <num>` | 连续多少次迭代无改善后停止 | 50 |
| `-W <num>` | 近关键组合输出的延迟窗口，以百分比计 | 1 |
| `-R <num>` | 要更新的关键节点比例，以百分比计 | 10 |
| `-N <num>` | 单个节点最多可调大的离散档数 | 1000 |
| `-D <num>` | 用户指定的延迟目标，以皮秒计 | 0 |
| `-G <num>` | 更新时的延迟间隔，以皮秒计 | 0 |
| `-T <num>` | 近似超时时间（秒） | 0 |
| `-X <num>` | 缓冲树估算比例 | 0 |
| `-B <num>` | 旁路变换频率 | 0 |
| `-c` | 有线负载模型时切换是否使用 | 否 |
| `-s` | 切换使用基于离开时间的时序余量 | 是 |
| `-d` | 切换将统计信息写入文件 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-w` | 切换更详细的日志输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

先核对时间单位、负载和约束。层数只反映结构，无法代替带库的延时分析。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L121) · [`Scl_CommandUpsize`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L1562)

处理函数中出现的符号 · [`Abc_SclCheckNtk`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L1728) · [`Abc_SclHasDelayInfo`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L1733) · [`Abc_SclUpsizePerform`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L1739)

[`map`](map.md) · [`print_level`](print_level.md) · [`print_stats`](print_stats.md) · [`read_lib`](read_lib.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
