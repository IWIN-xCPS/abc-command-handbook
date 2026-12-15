# `dchoice`

[English](../../en/commands/dchoice.md)

通过分区求解计算结构选择。可限制检查层级和 SAT 冲突开销，再交给支持选择的映射器。

![AIG 分区 → SAT 验证等价性 → 供映射选择的等价结构 · 等价结构可以暴露不同的割。保留两种结构，可把选择推迟到技术映射阶段。](../figures/dchoice.svg)

## 何时用

本例在普通工作区的与反相图（AIG）上操作。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md)

## 快速上手

```abc
read examples/pilot.blif
strash
dchoice
print_stats
```

输出示例

```text
pilot                         : i/o =   10/    3  lat =    0  and =     39 (choice = 6)  lev =  4
```

## 工作原理

示例 `and = 39 (choice = 6)` 包含互为替代的逻辑。映射时可以在不同位置选择不同实现，最终未必使用全部 39 个 AND。

结构选择把功能相同的不同子图保留在同一个等价类中，让后续映射器拥有更多实现候选。

## 参数

```text
dchoice [-C num] [-L num] [-blcvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-C num` | 每个节点的最大冲突次数 | 1000 |
| `-L num` | 待考虑节点的最大层级（0 表示不限） | 0 |
| `-b` | 切换是否在内部执行平衡 | 是 |
| `-l` | 切换是否更新层级 | 是 |
| `-c` | 切换是否用构造法计算结构选择 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

候选会增加图中节点。以相同映射参数比较最终面积和深度，并检查中间步骤是否保留选择。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L100) · [`Abc_CommandDChoice`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L267)

处理函数中出现的符号 · [`Abc_NtkDChoice`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L273)

[`dch`](dch.md) · [`&dch`](gia-dch.md) · [`if`](if.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
