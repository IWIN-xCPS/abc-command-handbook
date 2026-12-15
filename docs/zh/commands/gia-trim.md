# `&trim`

[English](../../en/commands/gia-trim.md)

移除没有扇出的输入及指定类型的常量输出。操作可能改变接口，比较前先核对端口对应关系。

![原始端口 → 删除无扇出的输入 → 裁剪选定的常量输出](../figures/gia-trim.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&trim
&ps
```

输出示例

```text
pilot    : i/o =     10/      3  and =      20  lev =    7 (   5.33)  mem = 0.00 MB
```

## 工作原理

本例端口仍为 10 入 3 出。若裁剪改变接口，做等价检查前需要恢复端口对应关系。

GIA 将与图按对象编号紧凑保存，供多数 `&` 命令使用。普通网络与 GIA 各有自己的当前对象。

## 参数

```text
&trim [-V num] [-iocpdh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-V num` | 指定要移除的常量主输出值，取 0 或 1 | both |
| `-i` | 切换移除主输入 | 是 |
| `-o` | 切换移除主输出 | 是 |
| `-c` | 切换额外移除由主输入直接驱动的主输出 | 否 |
| `-p` | 切换额外移除重复主输出 | 否 |
| `-d` | 切换使用双输出差异电路 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

在 GIA 中用 `&ps` 观察变化。要继续用普通网络命令，先确认是否需要 `&put` 取回结果。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L159) · [`Abc_CommandAbc9Trim`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L4036)

处理函数中出现的符号 · [`Gia_ManDupTrimmed`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L4088) · [`Gia_ManDupTrimmed2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L4091) · [`Gia_ManDupTrimmed3`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L4097)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
