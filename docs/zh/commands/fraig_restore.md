# `fraig_restore`

[English](../../en/commands/fraig_restore.md)

合并多次保存的 AIG 快照，利用功能等价关系把不同结构作为选择放回当前网络。

![多份 AIG 快照 → 合并功能等价的信号 → 带备选结构的 AIG · 平衡前后的快照可以用不同的树实现同一函数。合并后保留这些结构供映射选择。](../figures/fraig_restore.svg)

## 何时用

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`fraig_store`](fraig_store.md) → [`balance`](balance.md) → [`fraig_store`](fraig_store.md)

别名与简写 · `fres`

## 快速上手

```abc
read examples/pilot.blif
strash
fraig_store
balance
fraig_store
fraig_restore
print_stats
```

输出示例

```text
Fraiging part    1  (out of    1)  PI =    10. PO =     3. And =     31. Lev =    4.                                                                                          pilot      …
```

## 工作原理

示例的两份快照分别来自平衡前后，合并后显示 `choice = 4`。差异出现在四个选择位置，所以这个数可以大于快照数。

结构选择把功能相同的不同子图保留在同一个等价类中，让后续映射器拥有更多实现候选。

## 参数

```text
fraig_restore [-RDC num] [-h]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-R num` | 随机仿真向量数（127 < num < 32769） | design-dependent |
| `-D num` | 系统生成的仿真向量数（127 < num < 32769） | design-dependent |
| `-C num` | 每个 SAT 问题的回溯次数 | 1000 |
| `-h` | 显示命令用法 | — |

## 易错点

候选会增加图中节点。以相同映射参数比较最终面积和深度，并检查中间步骤是否保留选择。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L108) · [`Abc_CommandFraigRestore`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L1118)

处理函数中出现的符号 · [`Abc_NtkFraigRestore`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L1180)

[`dch`](dch.md) · [`&dch`](gia-dch.md) · [`if`](if.md) · [`read`](read.md) · [`strash`](strash.md) · [`fraig_store`](fraig_store.md) · [`balance`](balance.md) · [术语表](../glossary.md)
