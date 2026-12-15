# `&equiv_mark`

[English](../../en/commands/gia-equiv_mark.md)

依据外部比较电路标注等价关系。输入应来自 `&srm -s` 并经求解器至少部分处理。

![来自 &srm -s 的比较电路 → 读取已有求解结果 → 标记等价关系](../figures/gia-equiv_mark.svg)

## 何时用

比较电路已经有求解结果，想把这些信息标回原图时使用。

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
&equiv_mark checked-miter.aig
```

## 工作原理

默认要求比较电路的输出数等于原输出数加候选关系数。已证明的输出会给相应关系加标记，随后可用 `&reduce` 合并。

结构选择把功能相同的不同子图保留在同一个等价类中，让后续映射器拥有更多实现候选。

## 参数

```text
&equiv_mark [-fvh] <miter.aig>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-f` | 切换是否使用已筛选的等价关系 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

候选会增加图中节点。以相同映射参数比较最终面积和深度，并检查中间步骤是否保留选择。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L136) · [`Abc_CommandAbc9EquivMark`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L3616)

处理函数中出现的符号 · [`Gia_ManEquivMark`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L3618)

[`dch`](dch.md) · [`&dch`](gia-dch.md) · [`if`](if.md) · [术语表](../glossary.md)
