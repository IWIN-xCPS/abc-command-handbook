# `print_lut`

[English](../../en/commands/print_lut.md)

列出当前 LUT 库各宽度的面积和延迟，用来解释未指定 `-K` 时 `if` 所依赖的模型。

![LUT 库 → 按输入数定位 → 查看面积与引脚延迟](../figures/print_lut.svg)

## 何时用

想弄清映射器如何估算不同大小的查找表时，先查看当前库。

## 快速上手

```abc
print_lut
```

输出示例

```text
# The area/delay of k-variable LUTs:
# k    area     delay
1      1.00      1.00
2      1.00      1.00
3      1.00      1.00
4      1.00      1.00
```

## 工作原理

示例中一至四输入 LUT 的面积和延迟都为 1。按这个模型，单独一块二输入 LUT 与一块四输入 LUT 花费相同，串接两块则增加一层延迟。

一个 K 输入 LUT 能实现至多依赖 K 个叶节点的函数。映射时选择一组局部函数，覆盖输出所需的逻辑。

## 参数

```text
print_lut [-vh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-v` | 切换详细输出 | 是 |
| `-h` | 显示命令用法 | — |

## 易错点

固定 K 和输入网络，再对比 LUT 数与层数。多用几张表有时能缩短关键路径。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifCom.c#L62) · [`If_CommandPrintLut`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifCom.c#L209)

处理函数中出现的符号 · [`If_LibLutPrint`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifCom.c#L245)

[`if`](if.md) · [`&if`](gia-if.md) · [`print_stats`](print_stats.md) · [术语表](../glossary.md)
