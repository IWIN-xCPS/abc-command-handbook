# `stime`

[English](../../en/commands/stime.md)

根据 Liberty 时序模型做静态时序分析，用来检查映射或调整尺寸后的关键路径。

![映射后的单元 → 按 Liberty 传播延迟 → 关键路径时序](../figures/stime.svg)

## 何时用

示例准备步骤 · [`read_lib`](read_lib.md) → [`read`](read.md) → [`strash`](strash.md) → [`map`](map.md)

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
read_lib cells.lib
read examples/pilot.blif
strash
map
stime
```

## 工作原理

用 `-p` 追踪关键路径，用 `-a` 查看所有节点。若提示网络未按拓扑排序，先执行 `topo`，让每个门的输入到达时间能按顺序算出。

沿逻辑路径累计延时可以估算到达时间。要求时间与到达时间之差为裕量，负值提示约束未满足。

## 参数

```text
stime [-X num] [-capdh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-X num` | 估算树结构的最小 Cout/Cave 比值 | 0 |
| `-c` | 有线负载模型时切换是否使用 | 否 |
| `-a` | 显示所有节点的时序信息 | 否 |
| `-p` | 显示关键路径的时序信息 | 否 |
| `-d` | 切换将统计信息写入文件 | 否 |
| `-h` | 显示帮助信息 | — |

## 易错点

先核对时间单位、负载和约束。层数只反映结构，无法代替带库的延时分析。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L113) · [`Scl_CommandStime`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L944)

处理函数中出现的符号 · [`Abc_SclCheckNtk`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L998) · [`Abc_SclTimePerform`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L1009)

[`map`](map.md) · [`print_level`](print_level.md) · [`print_stats`](print_stats.md) · [`read_lib`](read_lib.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
