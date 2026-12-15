# `&read_cblif`

[English](../../en/commands/gia-read_cblif.md)

将 CBLIF 层次折叠成一张与反图。

![CBLIF 层次结构 → 折叠模块边界 → 一张与反图](../figures/gia-read_cblif.svg)

## 何时用

文件含多个模块时可按模块名指定入口。

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
&read_cblif design.cblif
&ps
```

## 工作原理

`-M block` 指定的是文件内的模型名。选定子模块后，`&ps` 的输入输出数应与该模块的接口对应。

文件中的对象编号、补边和输出顺序需要与当前 GIA 的编码对应。导入附加数据前先确定它属于哪张图。

## 参数

```text
&read_cblif [-M name] [-vh] <file>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-M name` | 要折叠的模块名 | &lt;root_module> |
| `-v` | 切换额外的详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

写出后在新会话中回读，核对端口数、寄存器数和顺序。重建图可能使旧编号失效。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L94) · [`Abc_CommandAbc9ReadCBlif`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L672)

处理函数中出现的符号 · [`Abc_NtkHieCecTest2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L674) · [`Extra_FileGetSimilarName`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L720)

[`&read`](gia-read.md) · [`&write`](gia-write.md) · [`&ps`](gia-ps.md) · [术语表](../glossary.md)
