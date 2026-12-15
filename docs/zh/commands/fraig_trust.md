# `fraig_trust`

[English](../../en/commands/fraig_trust.md)

将专门编码选择关系的积之和网络恢复为 AIG。输入中的备选实现被视为已经等价，须先确认来源。

![编码备选关系的与或式 → 采信已编码的等价关系 → 恢复 AIG 中的备选结构](../figures/fraig_trust.svg)

## 何时用

示例准备步骤 · [`read`](read.md)

别名与简写 · `ft`

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
read choices.blif
fraig_trust
print_stats
```

## 工作原理

程序会先检查网络是否像带选择的 AIG，再按约定恢复选择。普通 BLIF 即使能读成积之和网络，也未必满足这种结构编码。

结构选择把功能相同的不同子图保留在同一个等价类中，让后续映射器拥有更多实现候选。

## 参数

```text
fraig_trust [-h]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-d` | 源码 · 切换复制选项 `fDuplicate` | — |
| `-h` | 显示命令用法 | — |

## 易错点

候选会增加图中节点。以相同映射参数比较最终面积和深度，并检查中间步骤是否保留选择。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L106) · [`Abc_CommandFraigTrust`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L1002)

处理函数中出现的符号 · [`Abc_NtkFraigTrust`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L1033)

[`dch`](dch.md) · [`&dch`](gia-dch.md) · [`if`](if.md) · [`read`](read.md) · [术语表](../glossary.md)
