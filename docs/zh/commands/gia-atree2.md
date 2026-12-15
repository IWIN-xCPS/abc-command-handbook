# `&atree2`

[English](../../en/commands/gia-atree2.md)

统计异或、加法器与各位权区域。导出 JSON 可在两版电路之间比较识别结果。

![算术网络 → 按位权分组 → 异或门与加法器数量 · 本例识别出 8 个全加器，覆盖了全部 72 个与节点。](../figures/gia-atree2.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/lab/adder8.blif
strash
&get
&atree2 -J tree.json
```

生成文件 · `tree.json`

输出示例

```text
Arithmetic: XOR2 = 16. XOR3 = 8. XOR2 groups = 8. XOR2 depth = 2. Parity outside cells = 0.
Adders: HA = 0. FA = 8. Regions = 1. Normalizable = 1. Covered ANDs = 72 / 72.
Certified region words = 0. Closure attempts = 0. SAT conflicts = 0. Closure limits = 0.
…
Record limits = 0. Product-leaf limits = 0. Requested stages finished without reported effort limits.
Region boundary reasons: primary_input=17 primary_output=9.
```

## 工作原理

报告中的 `FA = 8` 表示八个全加器，`Covered ANDs = 72 / 72` 表明识别出的区域覆盖了整个加法器的与门。

输入输出、逻辑节点和层数描述不同维度。先确认电路表示，再选择要比较的字段。

## 参数

```text
&atree2 [-KTWL <num>] [-J <file>] [-avh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-K <num>` | 每个节点保留的割数，范围 1–64 | 16 |
| `-T <num>` | 运行时限（秒），0 表示不限 | 0 |
| `-W <num>` | 算术位宽上限，范围 1–65536 | 4096 |
| `-L <num>` | 分析层级，0 区域，1 字，2 乘积，3 表达式 | 3 |
| `-J <file>` | 写出详细的 JSON 报告 | 无 |
| `-a` | 切换是否对输出多项式及乘积做精确分析 | 否 |
| `-v` | 切换是否逐个报告所有区域 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

`and` 数与映射后的 `nd` 数口径不同。结构统计也无法证明功能等价。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L77) · [`Abc_CommandAbc9ATree2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L1340)

处理函数中出现的符号 · [`Acec2_SetDefaultParams`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L1348) · [`Acec2_Analyze`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L1375) · [`Acec2_ProfilePolynomial`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L1377) · [`Acec2_Print`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L1378) · [`Acec2_Free`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L1382)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`print_level`](print_level.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
