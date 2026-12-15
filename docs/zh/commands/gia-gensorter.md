# `&gensorter`

[English](../../en/commands/gia-gensorter.md)

生成成对排序网络。

![无序输入 → 成对比较并交换 → 有序输出](../figures/gia-gensorter.svg)

## 何时用

`-K` 是输入数的二进制对数，因此取 3 时有八个输入。

## 快速上手

```abc
&gensorter -K 3
&ps
```

输出示例

```text
sorter   : i/o =      8/      8  and =      38  lev =    6 (   5.25)  mem = 0.00 MB
```

## 工作原理

对布尔值，比较器的两个有序结果分别可用 AND 和 OR 表示。每次比较都保持 1 的总数，所以输入有三个 1 时，排序结果也恰有三个 1。

生成器用尺寸或结构参数构造测试对象。固定输入参数有助于把后续算法的差异与样本变化分开。

## 参数

```text
&gensorter [-K <num>] [-vh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-K num` | 输入数以 2 为底的对数 | undefined |
| `-v` | 切换详细信息输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

先用小规模参数，确认输出是内存对象还是磁盘文件，并检查覆盖风险。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L83) · [`Abc_CommandAbc9GenSorter`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L765)

处理函数中出现的符号 · [`Gia_ManGenSorter`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L767) · [`Abc_CommandAbc9GenComp`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L797)

[`read`](read.md) · [`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [术语表](../glossary.md)
