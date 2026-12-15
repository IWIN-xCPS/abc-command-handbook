# `testrand`

[English](../../en/commands/testrand.md)

批量生成十六进制真值表。

![六个变量 → 每张真值表 64 位 → 每个函数 16 个十六进制数码 · 六个独立输入给出 64 种赋值。每四个输出位合成一个十六进制数码，共需 16 位。](../figures/testrand.svg)

## 何时用

每个函数要求的正最小项数不能超过所有输入组合数。

## 快速上手

```abc
testrand -N 6 -F 8 -M 4 tables.txt
```

生成文件 · `tables.txt`

输出示例

```text
Generated 8 random 6-variable functions with 4 positive minterms and dumped them into file "tables.txt".
```

## 工作原理

六个输入对应 64 行真值表，每个函数可用 16 个十六进制数字表示。`-M 4` 指每个函数有四行输出为 1，`-F 8` 指生成八个函数。

真值表以每个输入组合对应的输出位描述函数。增加一个变量会让表长翻倍。

## 参数

```text
testrand [-NFMvh] <file>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-N <num>` | 输入变量数 | 0 |
| `-F <num>` | 随机生成的函数数量 | 0 |
| `-M <num>` | 随机函数中取值为 1 的最小项数 | 0 |
| `-v` | **不生效**。不改变输出的详细程度。 | — |
| `-h` | 显示命令用法 | — |

## 易错点

先用两输入与函数核对位序。输入置换、输入取反和输出取反都会改变编码。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L69) · [`Abc_CommandTestRand`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L110)

处理函数中出现的符号 · [`Abc_NtkRandFile`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L112)

[`read_truth`](read_truth.md) · [`print_dsd`](print_dsd.md) · [`print_io`](print_io.md) · [术语表](../glossary.md)
