# `print_mint`

[English](../../en/commands/print_mint.md)

统计各个局部 BDD 节点函数中输出为 1 的赋值数。要看整个输出函数，先折叠网络。

![pilot 的 14 号节点 → 枚举局部输入 → 统计输出为 1 的行数 · 与节点依赖两个输入。四种可能的赋值中，只有 11 贡献一个最小项。](../figures/print_mint.svg)

## 何时用

示例准备步骤 · [`read`](read.md) → [`bdd`](bdd.md)

## 快速上手

```abc
read examples/pilot.blif
bdd
print_mint
```

输出示例

```text
ObjId  14 : SuppSize =     2   MintCount =                                1
ObjId  15 : SuppSize =     2   MintCount =                                1
ObjId  16 : SuppSize =     2   MintCount =                                1
…
ObjId  26 : SuppSize =     2   MintCount =                                2
ObjId  27 : SuppSize =     2   MintCount =                                2
```

## 工作原理

示例首项 `SuppSize = 2` 且 `MintCount = 1`，表示四种局部输入组合中只有一种使输出为真。

真值表以每个输入组合对应的输出位描述函数。增加一个变量会让表长翻倍。

## 参数

```text
print_mint [-svwh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-s` | 源码 · 选项串包含此字母，未见对应操作分支，避免使用 | — |
| `-v` | 启用详细输出 | 否 |
| `-w` | 源码 · 选项串包含此字母，未见对应操作分支，避免使用 | — |
| `-h` | 显示命令用法 | — |

## 易错点

先用两输入与函数核对位序。输入置换、输入取反和输出取反都会改变编码。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L107) · [`Abc_CommandPrintMint`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L936)

处理函数中出现的符号 · [`Abc_ObjFaninNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L976) · [`Cudd_CountMinterm`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L977)

[`read_truth`](read_truth.md) · [`print_dsd`](print_dsd.md) · [`print_io`](print_io.md) · [`read`](read.md) · [`bdd`](bdd.md) · [术语表](../glossary.md)
