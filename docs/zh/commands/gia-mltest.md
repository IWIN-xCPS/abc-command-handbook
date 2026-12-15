# `&mltest`

[English](../../en/commands/gia-mltest.md)

将样本标注与组合 GIA 的第一个输出比较，报告错误数、准确率和简单猜测的得分。

![已标注的样本 → 对照第一个输出 → 错误数与准确率](../figures/gia-mltest.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
read examples/lab/and2.blif
strash
&get
&mltest -D report.txt test.pla
```

## 工作原理

数据行数必须是 64 的倍数，每行依次写输入位和一位标签。二输入与门的一行可以写成 `11 1`，最后的 1 是预期输出。

仿真把输入模式通过逻辑传播并采样输出。按位并行可在一次机器字运算中处理多个模式。

## 参数

```text
&mltest [-vh] [-D file] <file>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-D file` | 写入统计信息的文件名 | 无 |
| `-v` | **不生效**。不改变输出的详细程度。 | — |
| `-h` | 显示命令用法 | — |

## 易错点

记录模式数、随机种子和帧数。有限样本中没有观察到差异，仍需正式验证。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L108) · [`Abc_CommandAbc9MLTest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L1924)

处理函数中出现的符号 · [`Gia_ManTestOneFile`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L1926)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`cec`](cec.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
