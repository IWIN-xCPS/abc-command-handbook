# `timescale`

[English](../../en/commands/timescale.md)

按比例调整当前普通网络已有的时序信息。输入设计必须带时序管理器。

![已有时序数据 → 应用缩放系数 → 调整后的时间值](../figures/timescale.svg)

## 何时用

示例准备步骤 · [`read`](read.md)

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
read timed.blif
timescale -T 0.5
```

## 工作原理

`-T 0.5` 会同时将输入到达时间和输出要求时间减半，上升、下降两个方向都受影响。连续执行两次就只剩原值的四分之一。

沿逻辑路径累计延时可以估算到达时间。要求时间与到达时间之差为裕量，负值提示约束未满足。

## 参数

```text
timescale [-T float] [-h]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-T float` | 缩放乘数 | 0.010000 |
| `-h` | 显示命令用法 | — |
| `-v` | **仅帮助列出**。切换详细输出 | 否 |

## 易错点

先核对时间单位、负载和约束。层数只反映结构，无法代替带库的延时分析。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L86) · [`Abc_CommandTimeScale`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L1535)

处理函数中出现的符号 · [`Abc_NtkTimeScale`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L1537)

[`map`](map.md) · [`print_level`](print_level.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [术语表](../glossary.md)
