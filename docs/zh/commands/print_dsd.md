# `print_dsd`

[English](../../en/commands/print_dsd.md)

查看单输出函数的不交支撑分解。先用小函数判断哪些变量能分组，再尝试按层取余因子。

![真值表 8 → 拆分独立变量 → 读出与分解 · 输出式 (b*a) 的两个子函数各自只依赖一个输入。支撑集不相交意味着没有变量同时出现在两个子函数中。](../figures/print_dsd.svg)

## 何时用

示例准备步骤 · [`read_truth`](read_truth.md)

别名与简写 · `pd`

## 快速上手

```abc
read_truth 8
print_dsd
```

输出示例

```text
F = (b*a)
```

## 工作原理

示例的 `(b*a)` 把两路独立输入相与。表达式中每个变量只出现在一个子树里。

真值表以每个输入组合对应的输出位描述函数。增加一个变量会让表长翻倍。

## 参数

```text
print_dsd [-pcdh] [-N <num>]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-N <num>` | 计算余因子的层数 | 1 |
| `-p` | 切换打印分布信息 | 否 |
| `-c` | 切换递归计算余因子 | 否 |
| `-d` | 切换是否打印分解结果 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

先用两输入与函数核对位序。输入置换、输入取反和输出取反都会改变编码。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L117) · [`Abc_CommandPrintDsd`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L1489)

处理函数中出现的符号 · [`Kit_DsdTest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L1498) · [`Kit_DsdPrintCofactors`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L1499) · [`Dau_DecTrySets`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L1500) · [`Abc_NtkToAig`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L1550) · [`Abc_ObjFanin0`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L1553)

[`read_truth`](read_truth.md) · [`print_io`](print_io.md) · [术语表](../glossary.md)
