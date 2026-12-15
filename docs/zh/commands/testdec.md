# `testdec`

[English](../../en/commands/testdec.md)

在同一批真值表上测试布尔分解算法。`-A 1` 对不可冗余积之和做代数因式分解。

![同一批真值表 → 比较不同分解算法 → 汇总 AIG 节点数](../figures/testdec.svg)

## 何时用

示例准备步骤 · [`testrand`](testrand.md)

## 快速上手

```abc
testrand -N 6 -F 8 tables.txt
testdec -A 1 -v tables.txt
```

生成文件 · `tables.txt`

输出示例

```text
Generated 8 random 6-variable functions and dumped them into file "tables.txt".
Using truth tables from file "tables.txt"...
Applying factoring  to        8 funcs of  6 vars...
…
      7 :      F = ((!a + ((d + ((!b + ((c + e)(!e + !f)))(b + (c # f))))(b + ((c + (!d + !e))(!c + (e + !f))))))((a + ((!b + ((!c + (!d + !f))(c + (!e + f))))((b + (((c + d) + (!e + !f…
AIG nodes =      310  Time =     0.04 sec
```

## 工作原理

示例在八个函数上报告 `AIG nodes = 310`。这是整批函数的统计，对比不同算法时要复用同一个 `tables.txt`，避免样本变化影响结论。

真值表以每个输入组合对应的输出位描述函数。增加一个变量会让表长翻倍。

## 参数

```text
testdec [-AN <num>] [-vh] <file>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-A <num>` | 分解算法 | 0 |
| `-N <num>` | 支撑变量数（仅适用于二进制文件） | unused |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

先用两输入与函数核对位序。输入置换、输入取反和输出取反都会改变编码。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L127) · [`Abc_CommandTestDec`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L1707)

处理函数中出现的符号 · [`Abc_DecTest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L1709)

[`read_truth`](read_truth.md) · [`print_dsd`](print_dsd.md) · [`print_io`](print_io.md) · [`testrand`](testrand.md) · [术语表](../glossary.md)
