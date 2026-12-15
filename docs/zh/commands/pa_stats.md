# `pa_stats`

[English](../../en/commands/pa_stats.md)

报告当前布局的半周长线长估计和密度溢出，便于判断结构变换是否改善连线和拥挤程度。

![同一条网上的引脚 → 测量最小外接矩形 → 宽度与高度相加 · 一条网横跨 5 个单位、纵跨 3 个单位，对 HPWL 的贡献为 8。这是实际布线前的线长估计。](../figures/pa_stats.svg)

## 何时用

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`pa_place`](pa_place.md)

## 快速上手

```abc
read examples/pilot.blif
strash
pa_place
pa_stats
```

输出示例

```text
pa_stats: nodes = 20  HPWL = 46.248  overflow = 0.0990
```

## 工作原理

一条网络的 HPWL 是包围所有连接点的矩形宽度加高度。若横跨 5 个单位、纵跨 3 个单位，该网络贡献 8，实际绕障布线仍可能更长。

物理估算需要把逻辑对象与位置、连线或负载对应起来。节点重排可能改变这套对应关系。

## 参数

```text
pa_stats [-h]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-h` | 显示命令用法 | — |

## 易错点

核对坐标单位和网表版本。外部工具生成的文件应与本次设计配套。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/pa/paCommands.c#L385) · [`Pa_CommandStats`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/pa/paCommands.c#L153)

处理函数中出现的符号 · [`Pa_ManHasPlacement`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/pa/paCommands.c#L163) · [`Pa_PrintMetrics`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/pa/paCommands.c#L168)

[`map`](map.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`strash`](strash.md) · [`pa_place`](pa_place.md) · [术语表](../glossary.md)
