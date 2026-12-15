# `&prodadd`

[English](../../en/commands/gia-prodadd.md)

按两个操作数的位宽分别生成部分积和加法树的 AIGER 文件，可独立研究乘法器的两个阶段。

![两个操作数的位宽 → 拆分乘法的两个阶段 → 部分积与加法树各存一份](../figures/gia-prodadd.svg)

## 何时用

想分别优化乘法器的部分积生成和求和逻辑时使用。

## 快速上手

```abc
&prodadd -A 4 -B 4
```

生成文件 · `prod44.aig` · `tree44.aig`

输出示例

```text
Dumped files "prod44.aig" and "tree44.aig".
```

## 工作原理

四位无符号数相乘产生 16 个部分积。位 i 和位 j 相乘的权重是 2 的 (i + j) 次方，因此加法树按位权归并，最后输出 8 位。

生成器用尺寸或结构参数构造测试对象。固定输入参数有助于把后续算法的差异与样本变化分开。

## 参数

```text
&prodadd [-ABSscvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-A num` | 第一个操作数的位宽 | 4 |
| `-B num` | 第二个操作数的位宽 | 4 |
| `-S num` | 节点排序的随机种子 | 0 |
| `-s` | 切换有符号运算 | 否 |
| `-c` | 切换在加法树中使用超前进位加法器（CLA） | 否 |
| `-v` | **不生效**。不改变输出的详细程度。 | — |
| `-h` | 显示命令用法 | — |

## 易错点

先用小规模参数，确认输出是内存对象还是磁盘文件，并检查覆盖风险。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L81) · [`Abc_CommandAbc9ProdAdd`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L608)

处理函数中出现的符号 · [`Gia_ManProdAdderGen`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L669)

[`read`](read.md) · [`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [术语表](../glossary.md)
