# `testtruth`

[English](../../en/commands/testtruth.md)

对二进制真值表批次统计实现的 AND 数和层数。

![二进制真值表 → 逐个构造逻辑 → 与节点数和层数](../figures/testtruth.svg)

## 何时用

实现固定打印前五个结果，应准备足够多的函数。

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
testtruth tables06.bin
```

## 工作原理

程序从文件路径中遇到的第一串数字推断变量数，因此 `tables06.bin` 表示六变量函数。若目录名更早出现数字，可能导致表宽解析错误。

真值表以每个输入组合对应的输出位描述函数。增加一个变量会让表长翻倍。

## 参数

```text
testtruth [-vh] <file>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-v` | **不生效**。不改变输出的详细程度。 | — |
| `-h` | 显示命令用法 | — |

## 易错点

先用两输入与函数核对位序。输入置换、输入取反和输出取反都会改变编码。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L130) · [`Abc_CommandTestTruth`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L1984)

处理函数中出现的符号 · [`Kit_TruthTest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L1986)

[`read_truth`](read_truth.md) · [`print_dsd`](print_dsd.md) · [`print_io`](print_io.md) · [术语表](../glossary.md)
