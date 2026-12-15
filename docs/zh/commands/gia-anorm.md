# `&anorm`

[English](../../en/commands/gia-anorm.md)

识别并规范化加法树，为后续算术比较统一结构。未识别到时保留原图的副本。

![算术电路 GIA → 识别加法树 → 规范化匹配区域 · 加法器有八个位权层次。本例归一化后少用 16 个与节点，深度不变。](../figures/gia-anorm.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/lab/adder8.blif
strash
&get
&anorm
&ps
```

输出示例

```text
Processing tree 0:  Ranks = 8.  Adders = 8.  Leaves = 17.  Roots = 9.
adder8   : i/o =     17/      9  and =      56  lev =   18 (  11.78)  mem = 0.00 MB
```

## 工作原理

加法器示例报告八个位权层和八个加法器。规范化后 AND 从 72 降到 56，进位相关的最大深度仍为 18。

GIA 将与图按对象编号紧凑保存，供多数 `&` 命令使用。普通网络与 GIA 各有自己的当前对象。

## 参数

```text
&anorm [-bvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-b` | 切换是否处理 Booth 乘法器 | 否 |
| `-v` | 切换详细信息输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

在 GIA 中用 `&ps` 观察变化。要继续用普通网络命令，先确认是否需要 `&put` 取回结果。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L79) · [`Abc_CommandAbc9Anorm`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L508)

处理函数中出现的符号 · [`Acec_Normalize`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L534)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
