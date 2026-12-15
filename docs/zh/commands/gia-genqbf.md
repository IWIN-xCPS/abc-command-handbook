# `&genqbf`

[English](../../en/commands/gia-genqbf.md)

为归纳不变量搜索构造 QBF 比较电路。此版本限制为一帧、一个 LUT，寄存器数须足够。

![一帧状态转移 → 用一个 LUT 描述不变式 → 归纳检查的 QBF 比较电路](../figures/gia-genqbf.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/flows/bug.blif
strash
&get
&genqbf -F 1 -K 2 -N 1
&ps
```

输出示例

```text
pipeline : i/o =      7/      1  and =      18  lev =    6 (   6.00)  mem = 0.00 MB
```

## 工作原理

二输入 LUT 有 4 个真值表参数。加上示例电路的 1 个主输入和 2 个当前状态位，构造出的比较电路共有 7 个输入。

生成器用尺寸或结构参数构造测试对象。固定输入参数有助于把后续算法的差异与样本变化分开。

## 参数

```text
&genqbf [-FKN num] [-ovh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-F num` | 归纳使用的时帧数 | 1 |
| `-K num` | LUT 大小 | 6 |
| `-N num` | LUT 数量 | 1 |
| `-S str` | 源码 · 读取字符串参数 `pStr` | — |
| `-o` | 切换是否使用最后一个输出 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

先用小规模参数，确认输出是内存对象还是磁盘文件，并检查覆盖风险。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L97) · [`Abc_CommandAbc9GenQbf`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L1257)

处理函数中出现的符号 · [`Gia_GenQbfMiter`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L1259)

[`read`](read.md) · [`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
