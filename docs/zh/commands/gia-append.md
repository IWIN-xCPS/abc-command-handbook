# `&append`

[English](../../en/commands/gia-append.md)

把另一份 AIGER 电路并入当前图。默认各有输入和输出，选择共享输入时需核对接口。

![当前图与 AIGER 文件 → 默认各用各的输入 → 合并输出列表 · 两个与门各有独立输入，两个输出各自保留。若要比较两者还需构建 miter。](../figures/gia-append.svg)

## 何时用

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md) → [`&write`](gia-write.md)

## 快速上手

```abc
read examples/lab/and2.blif
strash
&get
&write orig.aig
&append orig.aig
&ps
```

生成文件 · `orig.aig`

输出示例

```text
and2     : i/o =      4/      2  and =       2  lev =    1 (   1.00)  mem = 0.01 MB
```

## 工作原理

把两个二输入与门并列后得到四个输入、两个输出。此时还没有用于检测输出差异的异或门。

文件中的对象编号、补边和输出顺序需要与当前 GIA 的编码对应。导入附加数据前先确定它属于哪张图。

## 参数

```text
&append [-ivh] <file>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-i` | 切换是否共享组合输入 | 否 |
| `-v` | **不生效**。不改变输出的详细程度。 | — |
| `-h` | 显示命令用法 | — |

## 易错点

写出后在新会话中回读，核对端口数、寄存器数和顺序。重建图可能使旧编号失效。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L162) · [`Abc_CommandAbc9Append`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L4266)

处理函数中出现的符号 · [`Extra_FileGetSimilarName`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L4310) · [`Gia_AigerRead`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L4316) · [`Gia_ManCiNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L4322) · [`Gia_ManDupAppend`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L4328)

[`&read`](gia-read.md) · [`&write`](gia-write.md) · [`&ps`](gia-ps.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
