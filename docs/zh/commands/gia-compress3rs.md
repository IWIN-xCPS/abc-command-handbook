# `&compress3rs`

[English](../../en/commands/gia-compress3rs.md)

用多轮重写压缩 GIA，允许逻辑变深。对照运行前后的 AND 数与最大层级。

![当前 GIA → 多轮重写 → 对照节点数与深度 · pilot 上的 &compress2rs 也得到 19 个与节点，但多一层逻辑。只比面积看不出区别。](../figures/gia-compress3rs.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&compress3rs
&ps
```

输出示例

```text
pilot    : i/o =     10/      3  and =      19  lev =    4 (   4.00)  mem = 0.00 MB
```

## 工作原理

同一示例中本命令和 `&compress2rs` 都得到 19 个 AND，前者为 4 层，后者为 5 层。

GIA 将与图按对象编号紧凑保存，供多数 `&` 命令使用。普通网络与 GIA 各有自己的当前对象。

## 参数

```text
&compress3rs [-vh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

在 GIA 中用 `&ps` 观察变化。要继续用普通网络命令，先确认是否需要 `&put` 取回结果。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L126) · [`Abc_CommandAbc9Compress3rs`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L2290)

处理函数中出现的符号 · [`Gia_ManCompress3rs`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L2292)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
