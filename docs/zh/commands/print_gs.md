# `print_gs`

[English](../../en/commands/print_gs.md)

结合当前 Liberty 库统计映射结果所用的门尺寸，可对照升档、降档前后的分布。

![已映射的门 → 查询 Liberty 规格 → 驱动档位分布](../figures/print_gs.svg)

## 何时用

示例准备步骤 · [`read_lib`](read_lib.md) → [`read`](read.md) → [`strash`](strash.md) → [`map`](map.md)

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
read_lib cells.lib
read examples/pilot.blif
strash
map
print_gs
```

## 工作原理

`Cell size` 按库中的规格序号分组。`Count` 后的百分比以门总数为分母，`Area` 后的百分比以总面积为分母，可找出数量少却占地大的规格。

输入输出、逻辑节点和层数描述不同维度。先确认电路表示，再选择要比较的字段。

## 参数

```text
print_gs [-h]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-h` | 显示帮助信息 | — |

## 易错点

`and` 数与映射后的 `nd` 数口径不同。结构统计也无法证明功能等价。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L112) · [`Scl_CommandPrintGS`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L789)

处理函数中出现的符号 · [`Abc_SclPrintGateSizes`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L821)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`print_level`](print_level.md) · [`read_lib`](read_lib.md) · [`read`](read.md) · [`strash`](strash.md) · [`map`](map.md) · [术语表](../glossary.md)
