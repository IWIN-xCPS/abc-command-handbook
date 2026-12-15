# `maxsize`

[English](../../en/commands/maxsize.md)

把已映射门统一换成各自类别中最大的规格，用作驱动能力实验的一个端点。

![已映射的门 → 比较示例面积 → 选择最大面积版本 · 若三个同功能单元的面积分别是 1、2 和 4，maxsize 选择面积 4 的版本。更大的输入负载可能拖慢上一级。](../figures/maxsize.svg)

## 何时用

示例准备步骤 · [`read_lib`](read_lib.md) → [`read`](read.md) → [`strash`](strash.md) → [`map`](map.md)

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
read_lib cells.lib
read examples/pilot.blif
strash
map
maxsize
print_gs
```

## 工作原理

工具按功能类别选择最大面积版本。更大的单元也会加重前级负载，因此要用 `stime` 验证整条路径是否变快。

沿逻辑路径累计延时可以估算到达时间。要求时间与到达时间之差为裕量，负值提示约束未满足。

## 参数

```text
maxsize [-vh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

先核对时间单位、负载和约束。层数只反映结构，无法代替带库的延时分析。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L120) · [`Scl_CommandMaxsize`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L1500)

处理函数中出现的符号 · [`Abc_SclCheckNtk`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L1529) · [`Abc_SclMinsizePerform`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L1540)

[`map`](map.md) · [`print_level`](print_level.md) · [`print_stats`](print_stats.md) · [`read_lib`](read_lib.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
