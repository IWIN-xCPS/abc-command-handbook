# `&read_gig`

[English](../../en/commands/gia-read_gig.md)

将 GIG 文件中的设计读入 GIA 工作区。

![GIG 设计 → 解析电路图 → GIA 工作区](../figures/gia-read_gig.svg)

## 何时用

读取后用 &ps 核对接口和规模。

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
&read_gig input.gig
&ps
```

## 工作原理

读取成功后由 GIA 管理器接管图。用 `&ps` 检查端口、与节点及寄存器数量。

文件中的对象编号、补边和输出顺序需要与当前 GIA 的编码对应。导入附加数据前先确定它属于哪张图。

## 参数

```text
&read_gig [-h] <file>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-h` | 显示命令摘要 | — |

## 易错点

写出后在新会话中回读，核对端口数、寄存器数和顺序。重建图可能使旧编号失效。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L141) · [`IoCommandReadGig`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L1773)

处理函数中出现的符号 · [`Gia_ManReadGig`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L1775)

[`&read`](gia-read.md) · [`&write`](gia-write.md) · [`&ps`](gia-ps.md) · [术语表](../glossary.md)
