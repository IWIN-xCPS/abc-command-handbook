# `&mulfind`

[English](../../en/commands/gia-mulfind.md)

按节点枚举割寻找乘法器结构。用 `-C` 调整每个节点考察的割数，观察是否仍能识别候选。

![与反图节点 → 逐节点枚举割 → 识别乘法器结构](../figures/gia-mulfind.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/lab/adder8.blif
strash
&get
&mulfind -v
```

输出示例

```text
Collected 1 NN functions and 1 NPN functions.  Time =     0.00 sec
Collected 16 NN functions and 384 NPN functions.  Time =     0.00 sec
Collected 16 NN functions and 960 NPN functions.  Time =     0.00 sec
…
Detected nodes by type:  Type0 = 8  Type1 = 0  Type2 = 0  Cut matching time =     0.00 sec
Detected 0 booth and 0 non-booth multipliers.
```

## 工作原理

加法器示例中 `Type0 = 8` 统计局部匹配的节点。最后一行两类乘法器的计数都是 0，说明这些局部特征不足以组成完整乘法器。

输入输出、逻辑节点和层数描述不同维度。先确认电路表示，再选择要比较的字段。

## 参数

```text
&mulfind [-C num] [-vh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-C num` | 每个节点计算的割数 | 8 |
| `-v` | 切换详细信息输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

`and` 数与映射后的 `nd` 数口径不同。结构统计也无法证明功能等价。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L88) · [`Abc_CommandAbc9MulFind`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L1117)

处理函数中出现的符号 · [`Gia_ManMulFind`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L1119)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`print_level`](print_level.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
