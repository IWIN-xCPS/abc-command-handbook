# `fraig_store`

[English](../../en/commands/fraig_store.md)

保存当前实现供稍后合并。优化前后各保存一次，再用 `fraig_restore` 同时利用两种结构。

![当前实现 → 检查接口 → 快照供 fraig_restore 使用 · 后续快照要与第一份快照核对接口。保存后的副本不随当前网络的变换而改变。](../figures/fraig_store.svg)

## 何时用

本例在普通工作区的与反相图（AIG）上操作。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md)

别名与简写 · `fsto`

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

新快照的接口会与第一份核对。若按名称也无法对齐，程序会清掉先前的快照，只保留新网络，因而不要交错保存不同设计。

结构选择把功能相同的不同子图保留在同一个等价类中，让后续映射器拥有更多实现候选。

## 参数

```text
fraig_store [-h]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-d` | 源码 · 切换复制选项 `fDuplicate` | — |
| `-h` | 显示命令用法 | — |

## 易错点

候选会增加图中节点。以相同映射参数比较最终面积和深度，并检查中间步骤是否保留选择。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L107) · [`Abc_CommandFraigStore`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L1062)

处理函数中出现的符号 · [`Abc_NtkFraigStore`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L1092)

[`dch`](dch.md) · [`&dch`](gia-dch.md) · [`if`](if.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
