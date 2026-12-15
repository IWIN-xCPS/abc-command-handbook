# `&gencomp`

[English](../../en/commands/gia-gencomp.md)

生成判断两个操作数是否满足 `a > b` 的电路。

![四位操作数 → 按无符号数比较 → 按有符号数比较 · 无符号的 1111 是 15。按四位有符号数解释则是 −1，与零比较的结果随之反转。](../figures/gia-gencomp.svg)

## 何时用

指定位宽后可选择有符号比较与输入交错排列。

## 快速上手

```abc
&gencomp -K 4
&ps
```

输出示例

```text
comp     : i/o =      8/      1  and =      13  lev =    5 (   5.00)  mem = 0.00 MB
```

## 工作原理

四位输入 `1111` 按无符号解释是 15，按有符号解释是 −1。把它与 `0000` 比较时，`-s` 会让大于判断从真变为假。

生成器用尺寸或结构参数构造测试对象。固定输入参数有助于把后续算法的差异与样本变化分开。

## 参数

```text
&gencomp [-K <num>] [-isvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-K num` | 输入位宽 | 4 |
| `-i` | 切换是否交错排列变量 | 否 |
| `-s` | 切换是否生成有符号比较器 | 否 |
| `-v` | 切换详细信息输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

先用小规模参数，确认输出是内存对象还是磁盘文件，并检查覆盖风险。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L82) · [`Abc_CommandAbc9GenComp`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L696)

处理函数中出现的符号 · [`Gia_ManDupGenComp`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L698)

[`read`](read.md) · [`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [术语表](../glossary.md)
