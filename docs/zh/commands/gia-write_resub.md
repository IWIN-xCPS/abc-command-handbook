# `&write_resub`

[English](../../en/commands/gia-write_resub.md)

将图写成重代入工具使用的描述，便于独立研究可替换节点与候选信号。这个例子还会写出同名 .sol 文件。

![GIA 图 → 编码重代入问题 → 问题文件与 .sol](../figures/gia-write_resub.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&write_resub case.resub
```

生成文件 · `case.resub` · `case.sol`

输出示例

```text
Finished writing resub file "case.resub".
Finished writing solution file "case.sol".
```

## 工作原理

本次同时得到 `case.resub` 与 `case.sol`。把问题和对应解配对保存，避免跨设计混用。

文件中的对象编号、补边和输出顺序需要与当前 GIA 的编码对应。导入附加数据前先确定它属于哪张图。

## 参数

```text
&write_resub [-ch] <file>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-c` | 源码 · 选项串包含此字母，未见对应操作分支，避免使用 | — |
| `-h` | 显示帮助信息 | — |

## 易错点

写出后在新会话中回读，核对端口数、寄存器数和顺序。重建图可能使旧编号失效。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L181) · [`IoCommandWriteResub`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L4542)

处理函数中出现的符号 · [`Gia_ManWriteResub`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L4544) · [`Gia_ManCiNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L4566)

[`&read`](gia-read.md) · [`&write`](gia-write.md) · [`&ps`](gia-ps.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
