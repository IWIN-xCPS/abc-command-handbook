# `&store`

[English](../../en/commands/gia-store.md)

在会话中保存不同的 AIG 结构并打印存储统计。清空存储会丢失已收集的结构。

![不同版本的与反图 → 保存互异结构 → 查看会话存储统计](../figures/gia-store.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&store
&store -p
```

输出示例

```text
Distribution of 1 stored items by reference count (<ref_count>=<num_items>): 1=1 ALL=1
```

## 工作原理

本例 `1=1` 表示引用计数为 1 的存储项有一个，`ALL` 给出总量。

GIA 将与图按对象编号紧凑保存，供多数 `&` 命令使用。普通网络与 GIA 各有自己的当前对象。

## 参数

```text
&store [-cpvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-c` | 切换清空存储区 | 否 |
| `-p` | 切换打印存储区统计 | 否 |
| `-v` | **不生效**。不改变输出的详细程度。 | — |
| `-h` | 显示命令用法 | — |

## 易错点

在 GIA 中用 `&ps` 观察变化。要继续用普通网络命令，先确认是否需要 `&put` 取回结果。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L126) · [`Abc_CommandAbc9Store`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L3562)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
