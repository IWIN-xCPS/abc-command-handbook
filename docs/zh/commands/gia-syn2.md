# `&syn2`

[English](../../en/commands/gia-syn2.md)

运行可设置延迟放宽比例的 AIG 综合。改变面积目标前先记录基准图的层数。

![基准与反图深度 → 设定延迟放宽比例 → 在预算内综合](../figures/gia-syn2.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&syn2
&ps
```

输出示例

```text
pilot    : i/o =     10/      3  and =      20  lev =    5 (   4.00)  mem = 0.00 MB
```

## 工作原理

允许的深度放宽量影响面积优化可探索的结构。本例输出 20 个与节点、5 层。

GIA 将与图按对象编号紧凑保存，供多数 `&` 命令使用。普通网络与 GIA 各有自己的当前对象。

## 参数

```text
&syn2 [-R num] [-akmdvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-R num` | 延迟放宽比例（num ≥ 0） | 20 |
| `-a` | 切换旧算法 | 否 |
| `-k` | 切换被映射图的粗化 | 是 |
| `-m` | 切换割最小化 | 否 |
| `-d` | 切换附加延迟优化 | 否 |
| `-v` | 切换详细信息输出 | 否 |
| `-w` | 切换附加信息输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

在 GIA 中用 `&ps` 观察变化。要继续用普通网络命令，先确认是否需要 `&put` 取回结果。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L133) · [`Abc_CommandAbc9Syn2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L2773)

处理函数中出现的符号 · [`If_DsdManVarNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L2831) · [`Gia_ManAigSyn2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L2837)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
