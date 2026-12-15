# `&filter`

[English](../../en/commands/gia-filter.md)

根据分区成员筛选已有等价类。

![两个候选类 → 只保留寄存器成员 → 或保留含寄存器的整个类 · Q₁ 和 Q₂ 是寄存器。-f 只保留寄存器成员，-g 则保留包含寄存器的整个类。](../figures/gia-filter.svg)

## 何时用

给出两个分区时可丢弃成员全部来自同一区域的类。

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
&filter part-a.txt part-b.txt
```

## 工作原理

`-f` 删除类中非寄存器成员，`-g` 则删除完全没有寄存器的类。二者要择一使用，同时指定会跳过这一步筛选。

结构选择把功能相同的不同子图保留在同一个等价类中，让后续映射器拥有更多实现候选。

## 参数

```text
&filter [-fgivh] <PartA_FileName> <PartB_FileName>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-f` | 切换是否仅保留寄存器 | 否 |
| `-g` | 切换是否删除不含寄存器的等价类 | 否 |
| `-i` | 切换是否使用寄存器输入代替寄存器输出 | 否 |
| `-v` | **不生效**。不改变输出的详细程度。 | — |
| `-h` | 显示命令用法 | — |

## 易错点

候选会增加图中节点。以相同映射参数比较最终面积和深度，并检查中间步骤是否保留选择。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L134) · [`Abc_CommandAbc9Filter`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L3471)

处理函数中出现的符号 · [`Abc_CommandAbc9Srm2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L3501) · [`Gia_ManFilterEquivsUsingLatches`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L3516) · [`Gia_ManFilterEquivsUsingParts`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L3522)

[`dch`](dch.md) · [`&dch`](gia-dch.md) · [`if`](if.md) · [术语表](../glossary.md)
