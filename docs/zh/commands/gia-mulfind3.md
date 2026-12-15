# `&mulfind3`

[English](../../en/commands/gia-mulfind3.md)

预留的乘法器识别命令，目前不会执行搜索。

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

可以用下面的例子观察它返回的内容。

```abc
read examples/lab/adder8.blif
strash
&get
&mulfind3 -v
```

## 工作原理

示例中 `-v` 没有输出，不能把它读成检测到零个乘法器。需要查看割匹配和候选数量时可改用 `&mulfind -v`。

## 参数

```text
&mulfind3 [-IF num] [-lvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-I num` | 第一个输入的已知位宽 | 0 |
| `-F num` | 扇出上限 | 4 |
| `-l` | 在使用文字和使用节点之间切换 | 否 |
| `-v` | 切换详细信息输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

`and` 数与映射后的 `nd` 数口径不同。结构统计也无法证明功能等价。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L89) · [`Abc_CommandAbc9MulFind3`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L1174)

处理函数中出现的符号 · [`Gia_ManMulFindNew`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L1176) · [`Abc_CommandAbc9MulFind`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L1219)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`print_level`](print_level.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
