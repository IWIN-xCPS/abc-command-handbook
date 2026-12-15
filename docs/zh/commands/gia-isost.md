# `&isost`

[English](../../en/commands/gia-isost.md)

用结构哈希路径检查组合输出锥的同构性，删除重复代表。可与 `&isonpn` 的分组对照。

![组合输出锥 → 按结构哈希匹配 → 删除重复逻辑锥](../figures/gia-isost.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&isost -v
&ps
```

输出示例

```text
Support computation =     0.00 sec
Nontrivial classes:
pilot    : i/o =     10/      3  and =      20  lev =    7 (   5.33)  mem = 0.00 MB
```

## 工作原理

如果两棵逻辑树仅在变量名上有区别，就值得检查结构同构。反过来，未分到同一组也不能排除用不同结构实现了同一函数。

组合等价验证把对应输出的差异组成一个查询。能使差异为真的输入就是反例。

## 参数

```text
&isost [-vh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

核对端口对应关系。达到资源上限时只能保留未决结论。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L125) · [`Abc_CommandAbc9IsoSt`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L3495)

处理函数中出现的符号 · [`Gia_ManIsoStrashReduce`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L3497)

[`cec`](cec.md) · [`miter`](miter.md) · [`sat`](sat.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
