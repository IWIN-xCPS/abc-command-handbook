# `&write_truth`

[English](../../en/commands/gia-write_truth.md)

逐输出导出 GIA 真值表。比较两个文件时先对齐输入次序、位序及进制。

![GIA 输出 → 逐函数求值 → 按序排列的真值表](../figures/gia-write_truth.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

别名与简写 · `&write_truths`

## 快速上手

```abc
read examples/lab/shared.blif
strash
&get
&write_truth truth.txt
```

生成文件 · `truth.txt`

## 工作原理

二进制与十六进制只是同一组输出位的两种书写方式。一个十六进制数字对应四位。

文件中的对象编号、补边和输出顺序需要与当前 GIA 的编码对应。导入附加数据前先确定它属于哪张图。

## 参数

```text
&write_truth [-rxbph] <file>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-r` | **不生效**。不会反转真值表位序。需要逆序时请在导出后处理。 | — |
| `-x` | 切换以十六进制写出 | 是 |
| `-b` | 切换使用二进制文件 | 否 |
| `-p` | 切换以 .type fr 写出 PLA | 否 |
| `-h` | 显示帮助信息 | — |

## 易错点

先核对输入的排列顺序。可以用同一电路分别写出带 `-r` 和不带 `-r` 的文件，两份文件的位序相同。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L175) · [`IoCommandWriteTruths`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L4211)

处理函数中出现的符号 · [`Abc_Truth6WordNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L4279) · [`Gia_ManCoNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L4282) · [`Gia_ManForEachCo`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L4283) · [`Gia_ObjComputeTruthTable`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L4285) · [`Abc_TtGetBit`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L4305)

[`&read`](gia-read.md) · [`&write`](gia-write.md) · [`&ps`](gia-ps.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
