# `testsupp`

[English](../../en/commands/testsupp.md)

从文件读取真值表，去掉函数不依赖的变量，再按支撑规模整理输出。

![分别将 x 置零和置一 → 两个余因子相等吗？ → 相等即可去掉 x · 若两个余因子在其余所有输入上都相同，翻转 x 就不会影响结果，函数可以去掉 x。](../figures/testsupp.svg)

## 何时用

示例准备步骤 · [`testrand`](testrand.md)

## 快速上手

```abc
testrand -N 6 -F 8 tables.txt
testsupp tables.txt
```

生成文件 · `tables.txt` · `tables_06.txt`

输出示例

```text
Generated 8 random 6-variable functions and dumped them into file "tables.txt".
Read and support-minimized 8 functions. Total support reduction 48 -> 48 (0.00 %).
The resulting function statistics:
Support size  6 : Dumped      8 truth tables into file "tables_06.txt".
```

## 工作原理

若把某个变量分别固定为 0 和 1 后得到同一函数，就可以删除这个变量。例中的 `tables_06.txt` 保存仍依赖六个变量的函数。

真值表以每个输入组合对应的输出位描述函数。增加一个变量会让表长翻倍。

## 参数

```text
testsupp [-vh] <file>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-v` | **不生效**。不改变输出的详细程度。 | — |
| `-h` | 显示命令用法 | — |

## 易错点

先用两输入与函数核对位序。输入置换、输入取反和输出取反都会改变编码。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L131) · [`Abc_CommandTestSupp`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L2031)

处理函数中出现的符号 · [`Abc_NtkSuppMinFile`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L2033)

[`read_truth`](read_truth.md) · [`print_dsd`](print_dsd.md) · [`print_io`](print_io.md) · [`testrand`](testrand.md) · [术语表](../glossary.md)
