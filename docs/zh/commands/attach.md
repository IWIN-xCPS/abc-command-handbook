# `attach`

[English](../../en/commands/attach.md)

为现有与或式节点逐个寻找功能匹配的库门。适合节点边界已经确定、只需恢复单元绑定的网络。

![边界固定的 SOP 节点 → 逐个匹配函数 → 每个匹配节点绑定一个门](../figures/attach.svg)

## 何时用

示例准备步骤 · [`read_genlib`](read_genlib.md) → [`read`](read.md)

## 快速上手

```abc
read_genlib examples/mapping/teaching.genlib
read examples/lab/and2.blif
attach
print_stats
```

输出示例

```text
Library gates are successfully attached to the nodes.
and2                          : i/o =    2/    1  lat =    0  nd =     1  edge =      2  area = 1.50  delay = 1.00  lev = 1
```

## 工作原理

示例的二输入与节点恰好匹配教学库的 `AND2`，面积为 1.50。若某节点需要多级门才能实现，应先分解或交给 `map` 选择覆盖。

标准单元库把布尔函数关联到具体门及其面积和时序模型。可用门型和输入极性会影响可行匹配。

## 参数

```text
attach [-h]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-h` | 显示命令用法 | — |

## 易错点

先确认所需的库格式和驱动条件。同一网表使用不同库得到的面积与延时不能直接比较。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L84) · [`Abc_CommandAttach`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L1417)

处理函数中出现的符号 · [`Abc_NtkAttach`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L1447)

[`read_genlib`](read_genlib.md) · [`map`](map.md) · [`unmap`](unmap.md) · [`read`](read.md) · [术语表](../glossary.md)
