# `symfun`

[English](../../en/commands/symfun.md)

按输入中 1 的个数指定对称函数的输出。

![三个输入 → 一的个数为 0、1、2、3 → 1110 表示与非函数 · 对称函数只取决于输入中 1 的个数。三输入与非门到权重 3 时输出才降为 0。](../figures/symfun.svg)

## 何时用

例如 `000111` 在五个输入中至少三个为 1 时取真。

## 快速上手

```abc
symfun 000111
print_stats
```

输出示例

```text
fee8e880
ex                            : i/o =    5/    1  lat =    0  nd =     1  edge =      5  cube =    16  lev = 1
```

## 工作原理

长度为 N+1 的字符串从权重 0 排到 N。依此规则，三输入与非应写成 `1110`，帮助示例中的 `1000` 只在全 0 时为真。

真值表以每个输入组合对应的输出位描述函数。增加一个变量会让表长翻倍。

## 参数

```text
symfun [-N num] [-cvh] <ones>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-N <num>` | 打印所有 N 变量对称函数的真值表 | not used |
| `-c` | 切换生成计数器 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

先用两输入与函数核对位序。输入置换、输入取反和输出取反都会改变编码。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L80) · [`Abc_CommandSymFun`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L1277)

处理函数中出现的符号 · [`Ntk_SymFunGenerate`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L1279) · [`Abc_SopGenerateCounters`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L1317) · [`Abc_NtkCreateWithNodes`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L1319) · [`Abc_TtSymFunGenerate`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L1352) · [`Extra_PrintHexadecimalString`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L1354)

[`read_truth`](read_truth.md) · [`print_dsd`](print_dsd.md) · [`print_io`](print_io.md) · [术语表](../glossary.md)
