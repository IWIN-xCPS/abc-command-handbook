# `testnpn`

[English](../../en/commands/testnpn.md)

测试布尔函数的 NPN 规范化或半规范化算法。按余因子中 1 的个数分类比穷举更适合快速筛选。

![真值表 → 按 NPN 形式归组 → 统计函数类数 · 通过输入置换、输入反相和可选的输出反相，可把多个真值表归到同一个代表。](../figures/testnpn.svg)

## 何时用

示例准备步骤 · [`testrand`](testrand.md)

## 快速上手

```abc
testrand -N 6 -F 8 tables.txt
testnpn -A 2 tables.txt
```

生成文件 · `tables.txt`

输出示例

```text
Generated 8 random 6-variable functions and dumped them into file "tables.txt".
Applying counting 1s          to        8 funcs of  6 vars...  Classes =        8  Time =     0.00 sec
```

## 工作原理

`-A 2` 按各变量余因子中 1 的个数计算半规范形式。`Classes = 8` 是这种算法得到的分类数，精确的 NPN 分类可用 `-A 1` 复核。

真值表以每个输入组合对应的输出位描述函数。增加一个变量会让表长翻倍。

## 参数

```text
testnpn [-AN <num>] [-dbvh] <file>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-A <num>` | 半规范形式的计算方法 | 0 |
| `-N <num>` | 支撑变量数（仅适用于二进制文件） | unused |
| `-d` | 切换将结果函数写入文件 | 否 |
| `-b` | 切换二进制导出 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

先用两输入与函数核对位序。输入置换、输入取反和输出取反都会改变编码。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L128) · [`Abc_CommandTestNpn`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L1800)

处理函数中出现的符号 · [`Abc_NpnTest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L1802)

[`read_truth`](read_truth.md) · [`print_dsd`](print_dsd.md) · [`print_io`](print_io.md) · [`testrand`](testrand.md) · [术语表](../glossary.md)
