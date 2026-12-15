# `&load2`

[English](../../en/commands/gia-load2.md)

将 `&save2` 的第二个快照直接转为当前图，随后清空该槽。再次恢复前必须重新保存。

![由 &save2 保存的快照 → 移入当前 GIA → 第二个槽随即清空](../figures/gia-load2.svg)

## 何时用

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md) → [`&if`](gia-if.md) → [`&save2`](gia-save2.md)

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&if -K 4
&save2
&load2
&ps
```

输出示例

```text
pilot    : i/o =     10/      3  and =      22  lev =    7 (   5.33)  mem = 0.00 MB
Mapping (K=4)  :  lut =      7  edge =      24  lev =    3 (2.00)  mem = 0.00 MB
```

## 工作原理

第二个槽和 `&save` 使用的槽相互独立。可让 `&load` 保留基准，用 `&save2` 和 `&load2` 暂存、取回另一个候选。

GIA 将与图按对象编号紧凑保存，供多数 `&` 命令使用。普通网络与 GIA 各有自己的当前对象。

## 参数

```text
&load2 [-h]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-h` | 显示命令用法 | — |

## 易错点

在 GIA 中用 `&ps` 观察变化。要继续用普通网络命令，先确认是否需要 `&put` 取回结果。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L89) · [`Abc_CommandAbc9Load2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L1549)

处理函数中出现的符号 · [`Gia_ManStopP`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L1569) · [`Sn_ForgetGiaDescriptor`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L1572)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [`read`](read.md) · [`strash`](strash.md) · [`&if`](gia-if.md) · [`&save2`](gia-save2.md) · [术语表](../glossary.md)
