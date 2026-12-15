# `superc`

[English](../../en/commands/superc.md)

给结构哈希 AIG 引入基于超级门的等价实现，让后续映射有更多结构可选。

![结构哈希 AIG → 寻找等价超级门 → 供映射选择的结构](../figures/superc.svg)

## 何时用

示例准备步骤 · [`read_genlib`](read_genlib.md) → [`read_super`](read_super.md) → [`read`](read.md) → [`strash`](strash.md)

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
read_genlib cells.genlib
read_super cells.super
read examples/pilot.blif
strash
superc
```

## 工作原理

若已有 GENLIB 却尚未读入超级门库，程序会从当前门库派生一份。需要指定预计算的门树集合时，先用 `read_super` 载入。

结构选择把功能相同的不同子图保留在同一个等价类中，让后续映射器拥有更多实现候选。

## 参数

```text
superc [-h]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-h` | 显示命令用法 | — |

## 易错点

候选会增加图中节点。以相同映射参数比较最终面积和深度，并检查中间步骤是否保留选择。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L85) · [`Abc_CommandSuperChoice`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L1472)

处理函数中出现的符号 · [`Abc_NtkSuperChoice`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L1476)

[`dch`](dch.md) · [`&dch`](gia-dch.md) · [`if`](if.md) · [`read_genlib`](read_genlib.md) · [`read_super`](read_super.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
