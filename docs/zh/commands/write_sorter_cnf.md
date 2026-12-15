# `write_sorter_cnf`

[English](../../en/commands/write_sorter_cnf.md)

为排序网络生成 CNF 测试实例。

![排序网络参数 → 生成排序约束子句 → CNF 测试实例](../figures/write_sorter_cnf.svg)

## 何时用

用位数和断言为 1 的位数控制问题规模。该例还生成 sorter4.blif。

## 快速上手

```abc
write_sorter_cnf -N 4 -Q 2 sort.cnf
```

生成文件 · `sort.cnf` · `sorter4.blif`

输出示例

```text
Hierarchy reader flattened 18 instances of logic boxes and left 0 black boxes.
Hierarchy reader flattened 18 instances of logic boxes and left 0 black boxes.
```

## 工作原理

四输入示例还生成了 `sorter4.blif`。保留该网络便于追溯 CNF 变量对应的逻辑。

真值表以每个输入组合对应的输出位描述函数。增加一个变量会让表长翻倍。

## 参数

```text
write_sorter_cnf [-N <num>] [-Q <num>] <file>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-N num` | 排序器的位数 | 16 |
| `-Q num` | 约束为 1 的位数 | 4 |
| `-h` | 显示帮助信息 | — |

## 易错点

先用两输入与函数核对位序。输入置换、输入取反和输出取反都会改变编码。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L173) · [`IoCommandWriteSortCnf`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L4014)

处理函数中出现的符号 · [`Abc_NtkWriteSorterCnf`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L4020)

[`read_truth`](read_truth.md) · [`print_dsd`](print_dsd.md) · [`print_io`](print_io.md) · [术语表](../glossary.md)
