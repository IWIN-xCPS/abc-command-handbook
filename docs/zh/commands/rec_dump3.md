# `rec_dump3`

[English](../../en/commands/rec_dump3.md)

将记录的子图写成 AIGER 库。若只需要函数，可切换到文本或二进制真值表输出。

![已记录的子图 → 规范化实现 → 输出 AIGER 或真值表](../figures/rec_dump3.svg)

## 何时用

示例准备步骤 · [`rec_start3`](rec_start3.md) → [`read`](read.md) → [`strash`](strash.md) → [`rec_add3`](rec_add3.md)

## 快速上手

```abc
rec_start3 -K 6
read examples/pilot.blif
strash
rec_add3
rec_dump3 sample.aig
rec_stop3
```

生成文件 · `sample.aig`

输出示例

```text
File name is not given on the command line. Starting a new record.
Before normalizing: Library has 23 classes and 29 AIG subgraphs with 74 AND nodes.
After normalizing:  Library has 23 classes and 28 AIG subgraphs with 73 AND nodes.
Normalization runtime =     0.00 sec
```

## 工作原理

例中规范化把 29 个子图减到 28 个，AND 数从 74 减到 73，函数类别仍为 23。减少的是同类备选结构，函数覆盖范围没有缩小。

子图记录库按局部功能收集实现，后续匹配可复用已经找到的结构。库和当前网络有独立的生命周期。

## 参数

```text
rec_dump3 [-abh] <file>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-a` | 切换把真值表写入 ASCII 文件 | 否 |
| `-b` | 切换把真值表写入二进制文件 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

先核对库代际、变量上限和初始化步骤。换库前保存需要保留的记录。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L122) · [`Abc_CommandRecDump3`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L1982)

处理函数中出现的符号 · [`Abc_NtkRecDumpTt3`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L1984) · [`Abc_NtkRecIsRunning3`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L2010) · [`Abc_NtkRecGetGia3`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L2031) · [`Gia_AigerWrite`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L2042)

[`rec_start3`](rec_start3.md) · [`rec_add3`](rec_add3.md) · [`rec_ps3`](rec_ps3.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
