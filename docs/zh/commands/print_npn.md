# `print_npn`

[English](../../en/commands/print_npn.md)

枚举给定十六进制真值表的 NPN 等价成员，观察变量置换和极性变化。

![二输入与函数 → 枚举 NPN 变换 → 八个不同函数 · 四种输入极性、两种排列和两种输出极性共 16 种选择。交换与门输入会使每个结果重复一次。](../figures/print_npn.svg)

## 何时用

两个真值表看起来不同，可能只是输入顺序或信号极性变了。用它查看这些变体。

## 快速上手

```abc
print_npn 8
```

输出示例

```text
The number of NPN configurations is 16 = 4 complementations * 2 permutations * 2 output polarities.
The number of unique functions 8 (out of 16).  Frequency = 2.  Representative: 1
```

## 工作原理

对两输入函数有四种输入取反、两种排列和两种输出相位，共 16 种配置，结果可能重复。

真值表以每个输入组合对应的输出位描述函数。增加一个变量会让表长翻倍。

## 参数

```text
print_npn [-vh] <truth>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-v` | 启用详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

先用两输入与函数核对位序。输入置换、输入取反和输出取反都会改变编码。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L105) · [`Abc_CommandPrintNpn`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L883)

处理函数中出现的符号 · [`Dau_PrintNpnFunctions`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L885) · [`Abc_TtReadHex`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L909)

[`read_truth`](read_truth.md) · [`print_dsd`](print_dsd.md) · [`print_io`](print_io.md) · [术语表](../glossary.md)
