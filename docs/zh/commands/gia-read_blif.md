# `&read_blif`

[English](../../en/commands/gia-read_blif.md)

通过层次 BLIF 专用路径建立 GIA，适合检查带子模型的设计展开后的规模。

![层次 BLIF → 展开子模型实例 → 查看展开后的 GIA](../figures/gia-read_blif.svg)

## 何时用

BLIF 文件里有子模型，想看展开之后的整张图有多大时使用。

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
&read_blif hierarchical.blif
&ps
```

## 工作原理

该读入路径要求有层次信息，并会断言顶层没有锁存器。对只有一个模型的平坦 BLIF，可先用 `read`、`strash` 和 `&get`。

文件中的对象编号、补边和输出顺序需要与当前 GIA 的编码对应。导入附加数据前先确定它属于哪张图。

## 参数

```text
&read_blif [-vh] <file>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-v` | 切换额外的详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

写出后在新会话中回读，核对端口数、寄存器数和顺序。重建图可能使旧编号失效。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L93) · [`Abc_CommandAbc9ReadBlif`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L602)

处理函数中出现的符号 · [`Abc_NtkHieCecTest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L604) · [`Extra_FileGetSimilarName`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L640)

[`&read`](gia-read.md) · [`&write`](gia-write.md) · [`&ps`](gia-ps.md) · [术语表](../glossary.md)
