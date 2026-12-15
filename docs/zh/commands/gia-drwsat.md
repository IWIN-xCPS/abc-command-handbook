# `&drwsat`

[English](../../en/commands/gia-drwsat.md)

快速执行重写、因式分解、再重写，供验证前化简普通 AIG。求解仍需单独执行。

![首次重写 → 重构局部逻辑 → 求解前再次重写](../figures/gia-drwsat.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&drwsat -v
&ps
```

输出示例

```text
&drw: ANDs 20 -> 20. Rewrites = 0. Merges = 0. Cut states = 25. Limited = 0.
&drw: import 0.000000  cuts 0.000000  evaluate 0.000000  update 0.000000  export 0.000000  total 0.000000 sec
&drf: ANDs 20 -> 20. Rewrites = 0. Merges = 0. Cuts = 8. Limited = 0.
…
&drw: import 0.000000  cuts 0.000000  evaluate 0.000000  update 0.000000  export 0.000000  total 0.000000 sec
pilot    : i/o =     10/      3  and =      20  lev =    7 (   5.33)  mem = 0.00 MB
```

## 工作原理

`-v` 会分三段报告每轮的 AND 数。示例三轮都是 `20 -> 20`，说明这条预处理流程没有缩小该电路。

GIA 将与图按对象编号紧凑保存，供多数 `&` 命令使用。普通网络与 GIA 各有自己的当前对象。

## 参数

```text
&drwsat [-bvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-b` | 切换是否在内部执行平衡 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

在 GIA 中用 `&ps` 观察变化。要继续用普通网络命令，先确认是否需要 `&put` 取回结果。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L137) · [`Abc_CommandAbc9Drwsat`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L2968)

处理函数中出现的符号 · [`Drw_ManRwsat`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L2988)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
