# `minsize`

[English](../../en/commands/minsize.md)

将所有已映射门换到各自类别的最小规格，建立统一的尺寸基准，再检查关键路径。

![已映射的门 → 比较示例面积 → 选择最小面积版本 · 若等价单元的面积分别是 1、2 和 4，minsize 选择面积 1 的版本。采用新电路前要用 stime 检查时序影响。](../figures/minsize.svg)

## 何时用

示例准备步骤 · [`read_lib`](read_lib.md) → [`read`](read.md) → [`strash`](strash.md) → [`map`](map.md)

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
read_lib cells.lib
read examples/pilot.blif
strash
map
minsize
print_gs
```

## 工作原理

同一功能的多个实例会被统一换成该类别的最小规格。若 `print_gs` 显示面积下降而 `stime` 报告变慢，可再用 `upsize` 只修复关键路径。

沿逻辑路径累计延时可以估算到达时间。要求时间与到达时间之差为裕量，负值提示约束未满足。

## 参数

```text
minsize [-vh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

先核对时间单位、负载和约束。层数只反映结构，无法代替带库的延时分析。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L119) · [`Scl_CommandMinsize`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L1438)

处理函数中出现的符号 · [`Abc_SclCheckNtk`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L1467) · [`Abc_SclMinsizePerform`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L1478)

[`map`](map.md) · [`print_level`](print_level.md) · [`print_stats`](print_stats.md) · [`read_lib`](read_lib.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
