# `print_kmap`

[English](../../en/commands/print_kmap.md)

把节点真值表按卡诺图排列，观察哪些相邻输入组合可合并。

![真值字 1000 → 行对应 b，列对应 a → 仅 a = b = 1 时为真 · 这张二变量卡诺图中唯一的 1 没有相邻的 1 可合并，两个输入文字都不能消去。](../figures/print_kmap.svg)

## 何时用

示例准备步骤 · [`read_truth`](read_truth.md)

别名与简写 · `pk`

## 快速上手

```abc
read_truth 8
print_kmap
```

输出示例

```text
Truth table: 8
 b \ a
    0   1
…
1 | 0 | 1 |
  +---+---+
```

## 工作原理

格子按格雷码排列，相邻格只差一个变量。合并相邻的两个 1 可以消去这个变量。

真值表以每个输入组合对应的输出位描述函数。增加一个变量会让表长翻倍。

## 参数

```text
print_kmap [-nh] <node>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-n` | 切换真实扇入名和占位名 | real |
| `-h` | 显示命令用法 | — |

## 易错点

先用两输入与函数核对位序。输入置换、输入取反和输出取反都会改变编码。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L112) · [`Abc_CommandPrintKMap`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L1224)

处理函数中出现的符号 · [`Abc_NodePrintKMap`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L1231) · [`Abc_NtkShow6VarFunc`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L1251) · [`Abc_ObjFanin0`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L1272) · [`Abc_NtkPo`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L1272) · [`Abc_ObjIsNode`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L1273)

[`read_truth`](read_truth.md) · [`print_dsd`](print_dsd.md) · [`print_io`](print_io.md) · [术语表](../glossary.md)
