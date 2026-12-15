# `&itpsimp`

[English](../../en/commands/gia-itpsimp.md)

利用无扇出锥内不会影响可观察结果的输入情形简化普通与反图。先去掉结构选择等扩展表示。

![无扇出锥 → 寻找不可观察的变化 → 简化局部逻辑 · 若 x 只能通过 x ∧ y 影响输出，则 y 为 0 时改变 x 不会影响该输出。](../figures/gia-itpsimp.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&itpsimp -v
&ps
```

输出示例

```text
&itpsimp: ANDs = 20 -> 20.  Time =     0.00 sec
pilot    : i/o =     10/      3  and =      20  lev =    4 (   3.67)  mem = 0.00 MB
```

## 工作原理

若节点 x 只经 `x AND y` 影响输出，y 为 0 时 x 可任取。示例中与节点总数保持 20，`&ps` 却显示深度从 7 层降为 4 层。

GIA 将与图按对象编号紧凑保存，供多数 `&` 命令使用。普通网络与 GIA 各有自己的当前对象。

## 参数

```text
&itpsimp [-vh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

在 GIA 中用 `&ps` 观察变化。要继续用普通网络命令，先确认是否需要 `&put` 取回结果。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L138) · [`Abc_CommandAbc9ItpSimp`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L3016)

处理函数中出现的符号 · [`Gia_ManHasChoices`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L3036) · [`Gia_ManBoxNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L3036) · [`Gia_ManXorNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L3037) · [`Gia_ManBufNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L3037) · [`Imc_ManRewriteOdc`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L3042)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
