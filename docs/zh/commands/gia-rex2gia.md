# `&rex2gia`

[English](../../en/commands/gia-rex2gia.md)

把正则表达式编译为时序与反图，以输入符号驱动自动机状态转移。

![正则表达式 → 编码符号驱动的状态转移 → 时序与反图自动机 · 第一次转移消耗 a，第二次消耗 b。匹配表达式 ab 需要依次读到这两个字符。](../figures/gia-rex2gia.svg)

## 何时用

想用一个时序电路识别符合表达式的输入序列时使用。

## 快速上手

```abc
&rex2gia ab
&ps
```

输出示例

```text
Input variable order: ab
ab       : i/o =      2/      1  ff =      2  and =       7  lev =    3 (   2.00)  mem = 0.00 MB
```

## 工作原理

对表达式 `ab`，日志中的 `Input variable order` 把 a、b 分别对应到两个输入。模拟字符串时每步选中一个符号，寄存器记录前面已匹配的进度。

生成器用尺寸或结构参数构造测试对象。固定输入参数有助于把后续算法的差异与样本变化分开。

## 参数

```text
&rex2gia [-avh] [string]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-a` | 切换按字母顺序排列输入符号 | 是 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

先用小规模参数，确认输出是内存对象还是磁盘文件，并检查覆盖风险。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L154) · [`Abc_CommandAbc9Rex2Gia`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L3484)

处理函数中出现的符号 · [`Gia_ManRex2Gia`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L3486)

[`read`](read.md) · [`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [术语表](../glossary.md)
