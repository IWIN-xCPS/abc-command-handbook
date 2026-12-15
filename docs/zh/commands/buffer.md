# `buffer`

[English](../../en/commands/buffer.md)

依据 Liberty 延迟和负载调整单元尺寸并插入缓冲器。可指定最大扇出以控制长驱动树。

![高扇出驱动门 → 核对 Liberty 负载 → 调好尺寸的缓冲树](../figures/buffer.svg)

## 何时用

示例准备步骤 · [`read_lib`](read_lib.md) → [`read`](read.md) → [`strash`](strash.md) → [`map`](map.md)

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
read_lib cells.lib
read examples/pilot.blif
strash
map
buffer
stime
```

## 工作原理

把一个大负载分给多个缓冲器可以减轻原驱动门的负担，也会新增逻辑级。先跑一次 `-s` 仅调整尺寸，可分辨插入缓冲器带来的额外收益。

沿逻辑路径累计延时可以估算到达时间。要求时间与到达时间之差为裕量，负值提示约束未满足。

## 参数

```text
buffer [-GSN num] [-sbpcvwh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-G <num>` | 目标增益百分比 | 300 |
| `-S <num>` | 目标转换时间，以皮秒计 | 100 |
| `-N <num>` | 最大扇出数 | 10 |
| `-s` | 切换仅调整单元尺寸 | 否 |
| `-b` | 在缓冲器和反相器之间切换 | 是 |
| `-p` | 切换在主输入端添加缓冲器 | 否 |
| `-c` | 有线负载模型时切换是否使用 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-w` | 切换更详细的日志输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

先核对时间单位、负载和约束。层数只反映结构，无法代替带库的延时分析。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L117) · [`Scl_CommandBuffer`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L1160)

处理函数中出现的符号 · [`Abc_SclComputeAverageSlew`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L1167) · [`Abc_SclHasDelayInfo`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L1253) · [`Abc_SclBufferingPerform`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L1259)

[`map`](map.md) · [`print_level`](print_level.md) · [`print_stats`](print_stats.md) · [`read_lib`](read_lib.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
