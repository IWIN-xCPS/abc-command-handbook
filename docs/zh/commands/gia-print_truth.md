# `&print_truth`

[English](../../en/commands/gia-print_truth.md)

用十六进制显示输出真值表，适合手算核对小函数。组合输入总数不能超过六个。

![至多 6 个输入 → 计算各输出函数 → 十六进制真值表 · 输入 11 对应第 3 位。按高位在前书写得到二进制 1000，即十六进制 8。](../figures/gia-print_truth.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/lab/and2.blif
strash
&get
&print_truth
```

输出示例

```text
Output        0 : 0x8
```

## 工作原理

把 `0x8` 写成四位二进制就是 `1000`。从最低位起依次读取输入编号 0、1、2、3 的结果，只有两位输入都为 1 时输出为 1。

真值表以每个输入组合对应的输出位描述函数。增加一个变量会让表长翻倍。

## 参数

```text
&print_truth [-OR num] [-vh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-O num` | 首个要打印的主输出索引 | 0 |
| `-R num` | 要抽取的输出数（可选） | all |
| `-v` | **不生效**。不改变输出的详细程度。 | — |
| `-h` | 显示命令用法 | — |

## 易错点

先用两输入与函数核对位序。输入置换、输入取反和输出取反都会改变编码。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L131) · [`Abc_CommandAbc9PrintTruth`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L2817)

处理函数中出现的符号 · [`Gia_LutComputeTruth6Simple`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L2819) · [`Gia_ManCoNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L2873) · [`Extra_PrintHex`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L2878) · [`Gia_ManCiNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L2878)

[`read_truth`](read_truth.md) · [`print_dsd`](print_dsd.md) · [`print_io`](print_io.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
