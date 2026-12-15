# `rec_add3`

[English](../../en/commands/rec_add3.md)

从当前 AIG 的局部割中收集子图，追加到已启动的 LMS 记录器。可在不同优化阶段重复采集。

![97 个候选子图 → 依次筛掉 20 和 48 个 → 库中新增 29 项 · 本例中 20 个候选未通过支撑大小检查，另有 48 个和已有结构同构。](../figures/rec_add3.svg)

## 何时用

示例准备步骤 · [`rec_start3`](rec_start3.md) → [`read`](read.md) → [`strash`](strash.md)

## 快速上手

```abc
rec_start3 -K 6
read examples/pilot.blif
strash
rec_add3
rec_ps3
rec_stop3
```

输出示例

```text
File name is not given on the command line. Starting a new record.
Library with 6 vars has 23 classes and 29 AIG subgraphs with 74 AND nodes.
Subgraphs tried                             =         97. (100.00 %)
…
Runtime: Other  =     0.00 sec (  0.00 %)
Runtime: TOTAL  =     0.00 sec (  0.00 %)
```

## 工作原理

例中尝试了 97 个子图，20 个因支撑规模被排除，48 个因同构被排除，余下 29 个入库。`Subgraphs tried` 和 `Subgraphs added` 分别反映搜索量和实际新增量。

子图记录库按局部功能收集实现，后续匹配可复用已经找到的结构。库和当前网络有独立的生命周期。

## 参数

```text
rec_add3 [-h]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-g` | 源码 · 启用 `fUseSOPB` | — |
| `-h` | 显示命令用法 | — |

## 易错点

先核对库代际、变量上限和初始化步骤。换库前保存需要保留的记录。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L121) · [`Abc_CommandRecAdd3`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L1931)

处理函数中出现的符号 · [`Abc_NtkRecIsRunning3`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L1956) · [`Abc_NtkRecAdd3`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L1961)

[`rec_start3`](rec_start3.md) · [`rec_ps3`](rec_ps3.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
