# `&resyn3rs`

[English](../../en/commands/gia-resyn3rs.md)

在多轮综合中穿插重代入，尝试让已有信号替代一部分新逻辑。可与 `&resyn3` 比较节点数和层数。

![多轮综合 → 用已有信号替换局部逻辑 → 对照与门数和深度](../figures/gia-resyn3rs.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&resyn3rs
&ps
```

输出示例

```text
pilot    : i/o =     10/      3  and =      19  lev =    4 (   3.67)  mem = 0.00 MB
```

## 工作原理

日志中的 `Resub6` 到 `Resub12` 表示逐步放宽重代入割的规模。示例与 `&resyn3` 一样得到 19 个与节点、4 层，额外搜索在这两项上没有收益。

GIA 将与图按对象编号紧凑保存，供多数 `&` 命令使用。普通网络与 GIA 各有自己的当前对象。

## 参数

```text
&resyn3rs [-vh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

在 GIA 中用 `&ps` 观察变化。要继续用普通网络命令，先确认是否需要 `&put` 取回结果。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L125) · [`Abc_CommandAbc9Resyn3rs`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L2243)

处理函数中出现的符号 · [`Gia_ManCompress3rs`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L2245)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
