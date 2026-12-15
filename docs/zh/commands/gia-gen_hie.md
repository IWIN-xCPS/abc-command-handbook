# `&gen_hie`

[English](../../en/commands/gia-gen_hie.md)

把 AIGER 模块连接成分层 Verilog，最多接受 16 个文件。前一模块输出数至少要达到下一模块输入数。

![AIGER 模块 → 按端口逐级连接 → 分层 Verilog](../figures/gia-gen_hie.svg)

## 何时用

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md) → [`&write`](gia-write.md)

## 快速上手

```abc
read examples/lab/and2.blif
strash
&get
&write orig.aig
&gen_hie -F block.v orig.aig
```

生成文件 · `block.v` · `orig.aig` · `orig.v`

输出示例

```text
Dumped Verilog file "orig.v"
Dumped hierarchical design into file "block.v"
```

## 工作原理

即使只给一个模块，示例也写出两个文件。`orig.v` 实现该模块，`block.v` 是实例化它的顶层，读回设计时应备齐两者。

生成器用尺寸或结构参数构造测试对象。固定输入参数有助于把后续算法的差异与样本变化分开。

## 参数

```text
&gen_hie [-F <file>] [-vh] <file[1]> <file[2]> ... <file[N]>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-F <file>` | 输出文件名（可选） | "sandwich.v" |
| `-v` | **不生效**。不改变输出的详细程度。 | — |
| `-h` | 显示命令用法 | — |

## 易错点

先用小规模参数，确认输出是内存对象还是磁盘文件，并检查覆盖风险。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L89) · [`Abc_CommandAbc9GenHie`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L2151)

处理函数中出现的符号 · [`Gia_GenSandwich`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L2153)

[`read`](read.md) · [`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [`&write`](gia-write.md) · [术语表](../glossary.md)
