# `short_names`

[English](../../en/commands/short_names.md)

用短字符串重命名输入、输出和锁存器。若后续仍按原端口名配对，可用 `-k` 保留输入输出名称。

![端口与锁存器名称 → 分配短名 → 用 -k 保留端口名](../figures/short_names.svg)

## 何时用

本例在普通工作区的与反相图（AIG）上操作。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md)

## 快速上手

```abc
read examples/pilot.blif
strash
short_names
print_io
```

输出示例

```text
Primary inputs (10):  0=pi0 1=pi1 2=pi2 3=pi3 4=pi4 5=pi5 6=pi6 7=pi7 8=pi8 9=pi9
Primary outputs (3): 0=po0 1=po1 2=po2
Latches (0):
```

## 工作原理

示例中 `print_io` 显示十个输入从 `pi0` 排到 `pi9`，三个输出另从 `po0` 开始编号。重命名前可先保存一份端口顺序表。

电路文件在端口、节点函数、锁存器和初始化的表达上各有约束。转换时必须选择目标格式能表示的结构。

## 参数

```text
short_names [-akh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-a` | 切换是否为主输入和主输出采用简单字符名称 | 否 |
| `-k` | 切换是否保留原主输入和主输出名称 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

用小文件往返读写，核对名称与初值。写文件前保留原件。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L135) · [`Abc_CommandShortNames`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L2187)

处理函数中出现的符号 · [`Abc_NtkCharNames`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L2216) · [`Abc_NtkCleanNames`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L2218) · [`Abc_NtkShortNames`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L2220)

[`read`](read.md) · [`print_io`](print_io.md) · [`write_blif`](write_blif.md) · [`strash`](strash.md) · [术语表](../glossary.md)
