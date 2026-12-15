# `&equiv_filter`

[English](../../en/commands/gia-equiv_filter.md)

剔除已被反例否定的推测归约关系。

![推测归约关系 → 应用反例 → 删除被否定的关系](../figures/gia-equiv_filter.svg)

## 何时用

要求会话已保存被否定的 SRM 输出编号数组。

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
&equiv_filter
```

## 工作原理

程序重新建立推测归约比较电路，将失败的输出编号映回候选关系。产生这些编号后若重排了图，映射就可能失效。

结构选择把功能相同的不同子图保留在同一个等价类中，让后续映射器拥有更多实现候选。

## 参数

```text
&equiv_filter [-vh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

候选会增加图中节点。以相同映射参数比较最终面积和深度，并检查中间步骤是否保留选择。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L137) · [`Abc_CommandAbc9EquivFilter`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L3681)

处理函数中出现的符号 · [`Gia_ManEquivFilter`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L3683)

[`dch`](dch.md) · [`&dch`](gia-dch.md) · [`if`](if.md) · [术语表](../glossary.md)
