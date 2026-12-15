# `power`

[English](../../en/commands/power.md)

结合 Liberty 模型和跨帧开关活动估计功耗。前缀帧可用于让电路先运行一段时间。

![前缀帧预热 → 统计开关活动 → 用 Liberty 估算功耗](../figures/power.svg)

## 何时用

示例准备步骤 · [`read_lib`](read_lib.md) → [`read`](read.md) → [`strash`](strash.md) → [`map`](map.md)

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
read_lib cells.lib
read examples/pilot.blif
strash
map
power
```

## 工作原理

`Static` 汇总单元漏电。`Dynamic` 是 `Internal` 和 `External` 之和，分别反映单元内部翻转和外部负载充放电的贡献。

沿逻辑路径累计延时可以估算到达时间。要求时间与到达时间之差为裕量，负值提示约束未满足。

## 参数

```text
power [-X num] [-F num] [-P num] [-ch]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-X num` | 估算树结构的最小 Cout/Cave 比值 | 0 |
| `-F num` | 估计开关活动的仿真帧数 | 48 |
| `-P num` | 估计开关活动的前缀帧数 | 16 |
| `-c` | 有线负载模型时切换是否使用 | 否 |
| `-h` | 显示帮助信息 | — |

## 易错点

先核对时间单位、负载和约束。层数只反映结构，无法代替带库的延时分析。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L114) · [`Scl_CommandPower`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L842)

处理函数中出现的符号 · [`Abc_SclCheckNtk`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L908) · [`Abc_SclPowerPerform`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L919)

[`map`](map.md) · [`print_level`](print_level.md) · [`print_stats`](print_stats.md) · [`read_lib`](read_lib.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
