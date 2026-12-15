# `&muxdec`

[English](../../en/commands/gia-muxdec.md)

用六变量余因子和多路选择树重新表示函数。入口接受 7 到 26 个组合输入，宽输入的真值表开销增长很快。

![7 至 26 个输入 → 构建六变量余因子 → 通过多路选择树选取 · 四个选择位的每种赋值留下一个六变量函数。选择器至多在 16 个这样的函数中选择。](../figures/gia-muxdec.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&muxdec
&ps
```

输出示例

```text
pilot    : i/o =     10/      3  and =      58  lev =   10 (   9.67)  mem = 0.00 MB
```

## 工作原理

十个输入留六个作数据，另外四个最多选出 16 个余因子。选择树也要消耗逻辑，示例从 20 个与节点增至 58 个。

GIA 将与图按对象编号紧凑保存，供多数 `&` 命令使用。普通网络与 GIA 各有自己的当前对象。

## 参数

```text
&muxdec [-vh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-v` | **不生效**。不改变输出的详细程度。 | — |
| `-h` | 显示命令用法 | — |

## 易错点

在 GIA 中用 `&ps` 观察变化。要继续用普通网络命令，先确认是否需要 `&put` 取回结果。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L151) · [`Abc_CommandAbc9MuxDec`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L3432)

处理函数中出现的符号 · [`Gia_ManPerformMuxDec`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L3434) · [`Gia_ManCiNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L3456)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
