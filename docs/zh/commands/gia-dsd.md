# `&dsd`

[English](../../en/commands/gia-dsd.md)

按不相交支撑分解折叠逻辑，将依赖不同输入集合的子函数分开处理。

![两个乘积项相或 → 分成两个不交的变量集 → 各自独立计算 · 两项乘积没有共用输入。将 c 换为 a 后，这种不相交划分不再成立。](../figures/gia-dsd.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&dsd
&ps
```

输出示例

```text
pilot    : i/o =     10/      3  and =      21  lev =    7 (   5.00)  mem = 0.00 MB
```

## 工作原理

例如 `(a ∧ b) ∨ (c ∧ d)` 的两个子函数没有共同输入，可分别分解。若把 `c` 换成 `a`，这个分组就不再满足支撑不相交的要求。

不相交支持分解尝试把函数拆成依赖互不重叠的输入集合的子函数。不能继续拆分的部分可能保留为整体。

## 参数

```text
&dsd [-vh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-l` | **不生效**。不能用它控制层级更新。 | — |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

先核对支持集和变量顺序。不同结构表示仍可能实现同一函数。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L157) · [`Abc_CommandAbc9Dsd`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L4087)

处理函数中出现的符号 · [`Gia_ManCollapseTest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L4089)

[`print_dsd`](print_dsd.md) · [`read_truth`](read_truth.md) · [`strash`](strash.md) · [`read`](read.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
