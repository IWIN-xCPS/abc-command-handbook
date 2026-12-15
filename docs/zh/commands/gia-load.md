# `&load`

[English](../../en/commands/gia-load.md)

从 `&save` 保存的最佳图复制出当前 GIA，连同已有映射一起恢复，方便从同一结果重试。

![由 &save 保存的最佳图 → 复制图及映射 → 可重复恢复的工作副本](../figures/gia-load.svg)

## 何时用

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md) → [`&if`](gia-if.md) → [`&save`](gia-save.md)

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&if -K 4
&save
&load
&ps
```

输出示例

```text
pilot    : i/o =     10/      3  and =      22  lev =    7 (   5.33)  mem = 0.00 MB
Mapping (K=4)  :  lut =      7  edge =      24  lev =    3 (2.00)  mem = 0.00 MB
```

## 工作原理

同一份快照可反复载入。示例中恢复后仍有 `Mapping` 行，7 个 LUT、3 层，可把它作为多组后续优化的起点。

GIA 将与图按对象编号紧凑保存，供多数 `&` 命令使用。普通网络与 GIA 各有自己的当前对象。

## 参数

```text
&load [-h]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-h` | 显示命令用法 | — |

## 易错点

在 GIA 中用 `&ps` 观察变化。要继续用普通网络命令，先确认是否需要 `&put` 取回结果。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L88) · [`Abc_CommandAbc9Load`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L1504)

处理函数中出现的符号 · [`Gia_ManStopP`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L1524) · [`Gia_ManDupWithAttributes`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L1525) · [`Sn_ForgetGiaDescriptor`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L1527)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [`read`](read.md) · [`strash`](strash.md) · [`&if`](gia-if.md) · [`&save`](gia-save.md) · [术语表](../glossary.md)
