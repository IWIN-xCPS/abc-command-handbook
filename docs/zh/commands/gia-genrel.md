# `&genrel`

[English](../../en/commands/gia-genrel.md)

按给定窗口输入和输出的节点编号枚举可行赋值，写出布尔关系供局部综合使用。

![窗口边界节点 → 枚举可行赋值 → 写出布尔关系 · 所选二输入与门的四种输入组合中，只有一种会输出 1。](../figures/gia-genrel.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/lab/and2.blif
strash
&get
&genrel -I 1,2 -O 3 rel.txt
```

生成文件 · `rel.txt` · `rel_rel.pla`

## 工作原理

`-I 1,2 -O 3` 取两个输入节点和一个输出节点。样例是与门，因此关系里输入 `11` 对应输出 `1`，其余三种输入都对应 `0`。

生成器用尺寸或结构参数构造测试对象。固定输入参数有助于把后续算法的差异与样本变化分开。

## 参数

```text
&genrel [-I n1,n2,...nN] [-O m1,m2,...,mM] [-vh] <filename>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-I list` | 窗口输入列表，用逗号分隔 | undefined |
| `-O list` | 窗口输出列表，用逗号分隔 | undefined |
| `-v` | 切换详细信息输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

先用小规模参数，确认输出是内存对象还是磁盘文件，并检查覆盖风险。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L90) · [`Abc_CommandAbc9GenRel`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L2211)

处理函数中出现的符号 · [`Gia_ManGenRel`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L2213)

[`read`](read.md) · [`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
