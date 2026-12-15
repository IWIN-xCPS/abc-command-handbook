# `&resub`

[English](../../en/commands/gia-resub.md)

单轮寻找可替换局部逻辑的现有信号。可限制新增节点数，默认控制深度增长。

![目标含有乘积项 → 复用附近的 u = ab → 用 u 驱动异或门 · 若 u = ab 已存在，候选式只需与 c 再异或一次。实际代价要按图的表示形式计算。](../figures/gia-resub.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&resub
&ps
```

输出示例

```text
pilot    : i/o =     10/      3  and =      20  lev =    7 (   5.33)  mem = 0.00 MB
```

## 工作原理

`-N 0` 仍允许复用现有信号。若某个内部节点已经算出了目标函数，就可直接改接，省去重新构造该函数所需的节点。

GIA 将与图按对象编号紧凑保存，供多数 `&` 命令使用。普通网络与 GIA 各有自己的当前对象。

## 参数

```text
&resub [-KNM num] [-flvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-K num` | 最大割大小（4 至 16） | 8 |
| `-N num` | 新增节点数上限（0 至 4） | 1 |
| `-M num` | 至少要节省的节点数 | 1 |
| `-f` | 切换降低搜索强度以加快搜索 | 否 |
| `-l` | 切换是否保持逻辑层数 | 是 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

在 GIA 中用 `&ps` 观察变化。要继续用普通网络命令，先确认是否需要 `&put` 取回结果。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L78) · [`Abc_CommandAbc9Resub`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L1147)

处理函数中出现的符号 · [`Gia_ManHasChoices`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L1183) · [`Gia_ManXorNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L1183) · [`Gia_ManBufNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L1183) · [`Gia_ManIsSeqWithBoxes`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L1188) · [`Gia_ManIsNormalized`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L1188)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
