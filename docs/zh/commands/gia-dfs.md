# `&dfs`

[English](../../en/commands/gia-dfs.md)

按深度优先顺序重排图对象。依赖旧节点编号的记录应在重排前保存。

![原节点编号 → 深度优先遍历 → 重新编号的图](../figures/gia-dfs.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&dfs
&ps
```

输出示例

```text
pilot    : i/o =     10/      3  and =      20  lev =    7 (   5.33)  mem = 0.00 MB
```

## 工作原理

示例前后都是 20 个 AND、7 层。遍历时先访问哪个扇入会影响节点的排列，而不会改变 AND 的两个操作数。

GIA 将与图按对象编号紧凑保存，供多数 `&` 命令使用。普通网络与 GIA 各有自己的当前对象。

## 参数

```text
&dfs [-ncfolvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-n` | 切换是否使用规范化顺序 | 否 |
| `-c` | 切换是否使用适合带选择节点 AIG 的排列顺序 | 否 |
| `-f` | 切换是否逆序遍历扇入 | 否 |
| `-o` | 切换是否逆序遍历输出 | 否 |
| `-l` | 切换是否按层级排序 | 否 |
| `-v` | **不生效**。不改变输出的详细程度。 | — |
| `-h` | 显示命令用法 | — |

## 易错点

在 GIA 中用 `&ps` 观察变化。要继续用普通网络命令，先确认是否需要 `&put` 取回结果。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L160) · [`Abc_CommandAbc9Dfs`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L4128)

处理函数中出现的符号 · [`Gia_ManDupChoices`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L4130) · [`Gia_ManDup`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L4174) · [`Gia_ManDupLevelized`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L4176) · [`Gia_ManDupOrderAiger`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L4178) · [`Gia_ManDupOrderDfsReverse`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L4180)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
