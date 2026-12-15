# `&struct`

[English](../../en/commands/gia-struct.md)

检查当前 LUT 映射使用的分解结构。需要先建立映射信息。

![现有 LUT 覆盖 → 检查局部分解 → 识别所用结构](../figures/gia-struct.svg)

## 何时用

本例先把电路映射到查找表（LUT），再使用映射结果。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md) → [`&if`](gia-if.md)

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&if -K 4
&struct
```

输出示例

```text
LUT5 = 7    LUT6 = 0  NonDec = 0 (0.00 %)    LUT7 = 0  NonDec = 0 (0.00 %)
```

## 工作原理

本例 K 为 4，7 个小 LUT 都计入 `LUT5` 桶，不能据此断言每个 LUT 都用了五路输入。

一个 K 输入 LUT 能实现至多依赖 K 个叶节点的函数。映射时选择一组局部函数，覆盖输出所需的逻辑。

## 参数

```text
&struct [-vh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-v` | 切换优化摘要输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

固定 K 和输入网络，再对比 LUT 数与层数。多用几张表有时能缩短关键路径。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L134) · [`Abc_CommandAbc9Struct`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L3018)

处理函数中出现的符号 · [`Gia_ManTestStruct`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L3020) · [`Gia_ManHasMapping`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L3043) · [`Gia_ManLutSizeMax`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L3048)

[`if`](if.md) · [`&if`](gia-if.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
