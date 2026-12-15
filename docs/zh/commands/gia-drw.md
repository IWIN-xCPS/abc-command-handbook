# `&drw`

[English](../../en/commands/gia-drw.md)

每个节点只选择一个割做快速重写。默认保留层级，可结合节点数判断局部收益。

![每个节点取一个割 → 尝试局部重写 → 检查节省的节点数 · 图中等式表示一种可能的改写。实测探索了 25 个割状态，实际执行了 0 次改写。](../figures/gia-drw.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&drw -v
&ps
```

输出示例

```text
&drw: ANDs 20 -> 20. Rewrites = 0. Merges = 0. Cut states = 25. Limited = 0.
&drw: import 0.000000  cuts 0.000000  evaluate 0.000000  update 0.000000  export 0.000000  total 0.000000 sec
pilot    : i/o =     10/      3  and =      20  lev =    7 (   5.33)  mem = 0.00 MB
```

## 工作原理

`Cut states = 25` 记录割搜索中的状态，`Rewrites = 0` 表示最终没有执行重写。搜索量与成功替换次数可以相差很大。

GIA 将与图按对象编号紧凑保存，供多数 `&` 命令使用。普通网络与 GIA 各有自己的当前对象。

## 参数

```text
&drw [-lvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-l` | 切换是否保持逻辑层数 | 是 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

在 GIA 中用 `&ps` 观察变化。要继续用普通网络命令，先确认是否需要 `&put` 取回结果。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L136) · [`Abc_CommandAbc9Drw`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L3071)

处理函数中出现的符号 · [`Gia_ManHasChoices`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L3091) · [`Gia_ManXorNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L3091) · [`Drw_ManRewrite`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L3096)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
