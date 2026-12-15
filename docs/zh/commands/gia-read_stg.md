# `&read_stg`

[English](../../en/commands/gia-read_stg.md)

读取状态转移图并构造 K 热码的时序与反图，用编码位中的 K 个有效位表示状态。

![状态转移图 → 每个状态用 K 个有效位 → 时序与反图](../figures/gia-read_stg.svg)

## 何时用

已有状态转移关系，想观察状态编码怎样影响生成的时序电路时使用。

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
&read_stg -K 2 machine.stg
```

## 工作原理

若用四位编码且 `-K 2`，从四位中选两位置 1 就有六种组合。用 `-v` 查看工具实际分配给各状态的码字。

文件中的对象编号、补边和输出顺序需要与当前 GIA 的编码对应。导入附加数据前先确定它属于哪张图。

## 参数

```text
&read_stg [-K <num>] [-vh] <file>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-K num` | 热码中有效位个数 K（1 ≤ K ≤ 5） | 1 |
| `-v` | 切换打印状态编码 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

写出后在新会话中回读，核对端口数、寄存器数和顺序。重建图可能使旧编号失效。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L95) · [`Abc_CommandAbc9ReadStg`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L752)

处理函数中出现的符号 · [`Gia_ManStgRead`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L800)

[`&read`](gia-read.md) · [`&write`](gia-write.md) · [`&ps`](gia-ps.md) · [术语表](../glossary.md)
