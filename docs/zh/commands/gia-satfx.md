# `&satfx`

[English](../../en/commands/gia-satfx.md)

利用 SAT 选择多个逻辑函数可复用的因子。每轮提取量和迭代次数是两个独立控制量。

![多个逻辑函数 → 用 SAT 选择因子 → 提取共享逻辑 · 引入新因子需要逻辑资源。复用节省的资源必须超过这一代价，才能获得净收益。](../figures/gia-satfx.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&satfx -I 1
```

输出示例

```text
Iteration 0 (Aux = 1019)
.i 10
.o 1
…
Cubes = 1.  Reduced = 2.  Lits = 8
Divisors = 29.
```

## 工作原理

提取因子会引入共享节点。只有多个使用点节省的逻辑足以抵消新节点，才有净收益。默认先分解第一个输出，`11111111--` 中的两个横线表示该项不关心最后两个输入。

GIA 将与图按对象编号紧凑保存，供多数 `&` 命令使用。普通网络与 GIA 各有自己的当前对象。

## 参数

```text
&satfx [-ID num] [-dvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-I num` | 提取公因子的迭代次数 | 5 |
| `-D num` | 每轮提取的公因子数 | 10 |
| `-d` | 切换分解首个输出 | 是 |
| `-v` | **不生效**。不改变输出的详细程度。 | — |
| `-h` | 显示命令用法 | — |

## 易错点

在 GIA 中用 `&ps` 观察变化。要继续用普通网络命令，先确认是否需要 `&put` 取回结果。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L166) · [`Abc_CommandAbc9SatFx`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L4820)

处理函数中出现的符号 · [`Bmc_FxCompute`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L4822) · [`Bmc_FxComputeOne`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L4823)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
