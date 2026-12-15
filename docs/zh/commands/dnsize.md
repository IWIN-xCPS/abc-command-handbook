# `dnsize`

[English](../../en/commands/dnsize.md)

在时序允许的位置换用较小驱动规格的同类单元。用 `stime` 复核缩小后的时序余量。

![以一条路径的裕量为例 → 更小的单元增加 8 ps → 局部仍有 12 ps 裕量 · 本例先假设其他延迟不变。变小的输入电容也会改变上一级负载，最后要重新计算时序。](../figures/dnsize.svg)

## 何时用

示例准备步骤 · [`read_lib`](read_lib.md) → [`read`](read.md) → [`strash`](strash.md) → [`map`](map.md)

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
read_lib cells.lib
read examples/pilot.blif
strash
map
dnsize
stime
```

## 工作原理

若某支路比要求时间早到 20 ps，换小单元增加 8 ps 后局部仍有 12 ps 余量。实际换档也会改变上游负载，因此还要复核整条路径。

沿逻辑路径累计延时可以估算到达时间。要求时间与到达时间之差为裕量，负值提示约束未满足。

## 参数

```text
dnsize [-IJNDGTX num] [-csdvwh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-I <num>` | 缩小单元尺寸的迭代次数 | 5 |
| `-J <num>` | 连续多少次迭代无改善后停止 | 50 |
| `-N <num>` | 单个节点最多可调小的离散档数 | 1000 |
| `-D <num>` | 用户指定的延迟目标，以皮秒计 | 0 |
| `-G <num>` | 更新时的延迟间隔，以皮秒计 | 1000 |
| `-T <num>` | 近似超时时间（秒） | 0 |
| `-X <num>` | 缓冲树估算比例 | 0 |
| `-c` | 有线负载模型时切换是否使用 | 否 |
| `-s` | 切换使用基于离开时间的时序余量 | 是 |
| `-d` | 切换将统计信息写入文件 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-w` | 切换更详细的日志输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

先核对时间单位、负载和约束。层数只反映结构，无法代替带库的延时分析。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L122) · [`Scl_CommandDnsize`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L1775)

处理函数中出现的符号 · [`Abc_SclCheckNtk`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L1905) · [`Abc_SclHasDelayInfo`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L1910) · [`Abc_SclDnsizePerform`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L1916)

[`map`](map.md) · [`print_level`](print_level.md) · [`print_stats`](print_stats.md) · [`read_lib`](read_lib.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
