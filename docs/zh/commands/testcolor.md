# `testcolor`

[English](../../en/commands/testcolor.md)

调用内置颜色输出测试，检查终端能否正常显示带颜色的消息。

## 何时用

终端中某些文字看不清时，用色块检查前景色和背景色的搭配。

## 快速上手

```abc
testcolor
```

输出示例

```text
Background     00   01   02   03   04   05   06   07   08   09   10   11   12   13   14   15
Foreground 00  Hi   Hi   Hi   Hi   Hi   Hi   Hi   Hi   Hi   Hi   Hi   Hi   Hi   Hi   Hi   Hi
Foreground 01  Hi   Hi   Hi   Hi   Hi   Hi   Hi   Hi   Hi   Hi   Hi   Hi   Hi   Hi   Hi   Hi
…
Foreground 14  Hi   Hi   Hi   Hi   Hi   Hi   Hi   Hi   Hi   Hi   Hi   Hi   Hi   Hi   Hi   Hi
Foreground 15  Hi   Hi   Hi   Hi   Hi   Hi   Hi   Hi   Hi   Hi   Hi   Hi   Hi   Hi   Hi   Hi
```

## 工作原理

按行读前景色、按列读背景色，编号均为 00 至 15。两者相同的格子里文字可能与背景融为一体。

图形视图把网络对象与依赖关系投影成节点和边。适合从输出反向追踪小逻辑锥。

## 参数

没有单独列出的短选项。

## 易错点

检查本地渲染器和图形环境。先缩小范围，避免把整张大图交给布局器。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L77) · [`Abc_CommandTestColor`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L1027)

处理函数中出现的符号 · [`Abc_ColorTest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L1029)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [术语表](../glossary.md)
