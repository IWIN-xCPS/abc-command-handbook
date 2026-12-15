# `&drf`

[English](../../en/commands/gia-drf.md)

对普通 GIA 做一轮因式分解，缓存可复用的分解结果。默认限制层数增长。

![局部与门锥 → 因式分解并复用结果 → 受深度限制的替换](../figures/gia-drf.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&drf -v
&ps
```

输出示例

```text
&drf: ANDs 20 -> 20. Rewrites = 0. Merges = 0. Cuts = 8. Limited = 0.
&drf: shape-cache hits 0  resident 0.
&drf: factor-cache hits 0  resident 8. Clears = 0.
&drf: import 0.001000  cuts 0.000000  evaluate 0.000000  update 0.000000  export 0.000000  total 0.001000 sec
pilot    : i/o =     10/      3  and =      20  lev =    7 (   5.33)  mem = 0.00 MB
```

## 工作原理

`factor-cache` 的 `resident 8` 表示缓存中有 8 项，`hits 0` 表示本轮尚未复用。是否真的改写要看 `Rewrites`，例中也是 0。

GIA 将与图按对象编号紧凑保存，供多数 `&` 命令使用。普通网络与 GIA 各有自己的当前对象。

## 参数

```text
&drf [-lvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-l` | 切换是否保持逻辑层数 | 是 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

在 GIA 中用 `&ps` 观察变化。要继续用普通网络命令，先确认是否需要 `&put` 取回结果。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L139) · [`Abc_CommandAbc9Drf`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L3124)

处理函数中出现的符号 · [`Gia_ManHasChoices`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L3144) · [`Gia_ManMuxNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L3144) · [`Gia_ManXorNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L3144) · [`Gia_ManBufNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L3144) · [`Drf_ManRefactor`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L3149)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
