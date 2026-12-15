# `&loadaig`

[English](../../en/commands/gia-loadaig.md)

复制 `&saveaig` 的图快照覆盖当前 GIA，可用来撤回一次试验性的结构变换。

![由 &saveaig 保存的快照 → 复制已保存的与反图 → 覆盖当前 GIA](../figures/gia-loadaig.svg)

## 何时用

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md) → [`&saveaig`](gia-saveaig.md) → [`&b`](gia-b.md)

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&saveaig
&b
&loadaig
&ps
```

输出示例

```text
pilot    : i/o =     10/      3  and =      20  lev =    7 (   5.33)  mem = 0.00 MB
```

## 工作原理

示例在平衡前保存图，恢复后 `lev` 回到 7。把 `&ps` 也放到 `&b` 与 `&loadaig` 之间，就能对照被撤回的深度变化。

GIA 将与图按对象编号紧凑保存，供多数 `&` 命令使用。普通网络与 GIA 各有自己的当前对象。

## 参数

```text
&loadaig [-h]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-h` | 显示命令用法 | — |

## 易错点

在 GIA 中用 `&ps` 观察变化。要继续用普通网络命令，先确认是否需要 `&put` 取回结果。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L90) · [`Abc_CommandAbc9LoadAig`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L1598)

处理函数中出现的符号 · [`Gia_ManStopP`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L1618) · [`Gia_ManDupWithAttributes`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L1619) · [`Sn_ForgetGiaDescriptor`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L1621)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [`read`](read.md) · [`strash`](strash.md) · [`&saveaig`](gia-saveaig.md) · [`&b`](gia-b.md) · [术语表](../glossary.md)
