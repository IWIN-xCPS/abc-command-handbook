# `&rewire`

[English](../../en/commands/gia-rewire.md)

通过多轮改接和提取共享项优化与反图。默认迭代预算较大，初试可同时限制轮数和时间。

![与反图连线 → 改接局部逻辑 → 提取共享项](../figures/gia-rewire.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&rewire -I 2 -T 2
&ps
```

输出示例

```text
Initial target    :    20 (AND2 =    20 Level =   7)
Iteration       1(1) :    20 (AND2 =    20 Level =   7) -> Iteration       2(1) :    20 (AND2 =    20 Level =   7) -> Total solving time =       0.00 sec
Cumulatively reduced area by 0.00 % (20 -> 20) after 2 iterations.
pilot    : i/o =     10/      3  and =      20  lev =    7 (   5.33)  mem = 0.00 MB
```

## 工作原理

本例 `20 -> 20` 指与节点数，因而面积降幅显示 0%。若要按单元映射结果评价改接，先准备好目标库再切换 `-M`。

GIA 将与图按对象编号紧凑保存，供多数 `&` 命令使用。普通网络与 GIA 各有自己的当前对象。

## 参数

```text
&rewire [-IEGDFLRMASTV <num>] [-csh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-I <num>` | 迭代次数 | 100000 |
| `-E <num>` | 要为所有节点添加的扇入总数 | 128 |
| `-G <num>` | 要为单个节点添加的扇入数 | 4 |
| `-D <num>` | 要提取的共享除子数（-1 表示不限） | -1 |
| `-F <num>` | 单节点扇入数上限 | 8 |
| `-S <num>` | 随机种子（0 为随机生成，≥ 1 为用户指定） | 1 |
| `-T <num>` | 超时时间，以秒计（0 表示不限） | 0 |
| `-M <num>` | 优化目标 | aig |
| `-A <num>` | 选择实验性映射器（0 为 amap，1 为 &nf，2 为 &simap） | 0 |
| `-L <num>` | 局部搜索距离（0 表示不限） | 0 |
| `-R <num>` | 层数约束（0 表示不限，1 表示保持原层数） | 0 |
| `-C <file>` | 指定外部关心集的 AIGER 文件 | — |
| `-V <num>` | 输出详细程度 | 1 |
| `-c` | 检查等价性 | 否 |
| `-s` | 切换累积结构选择 | 否 |
| `-d` | 切换在映射前运行 dch | 是 |
| `-t` | 切换时序驱动的改接 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

在 GIA 中用 `&ps` 观察变化。要继续用普通网络命令，先确认是否需要 `&put` 取回结果。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L147) · [`Abc_CommandAbc9Rewire`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L4512)

处理函数中出现的符号 · [`Gia_ManRewire`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L4514) · [`Gia_AigerRead`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L4630)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
