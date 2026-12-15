# `&deepsyn`

[English](../../en/commands/gia-deepsyn.md)

通过多轮综合寻找规模更小的图。可限制总时间和连续无改善的轮数，部分模式还依赖 LMS 库。

![初始逻辑图 → 探索不同综合序列 → 记录当前最小规模](../figures/gia-deepsyn.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&deepsyn -I 1 -J 1 -T 1 -v
&ps
```

输出示例

```text
Completed 1 iterations without improvement in 0.03 seconds.
pilot    : i/o =     10/      3  and =      20  lev =    7 (   5.33)  mem = 0.00 MB
```

## 工作原理

默认路径每轮从输入图的副本重新出发，随机种子依次加一。`-I` 指定尝试次数，`-J` 控制单次尝试能容忍多少步没有改善。

GIA 将与图按对象编号紧凑保存，供多数 `&` 命令使用。普通网络与 GIA 各有自己的当前对象。

## 参数

```text
&deepsyn [-IJTAS <num>] [-tcovh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-I <num>` | 迭代次数 | 1 |
| `-J <num>` | 允许连续无改善的步数 | 1000000000 |
| `-T <num>` | 超时时间（秒，0 表示不限时） | 0 |
| `-A <num>` | 停止搜索的节点数阈值（0 表示不限） | 0 |
| `-S <num>` | 用户指定的随机种子（0 ≤ num ≤ 100） | 0 |
| `-t` | 切换是否使用二输入 LUT | 否 |
| `-c` | 切换是否计算结构选择 | 否 |
| `-o` | 切换是否启用优化 | 否 |
| `-v` | 切换优化摘要输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

在 GIA 中用 `&ps` 观察变化。要继续用普通网络命令，先确认是否需要 `&put` 取回结果。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L149) · [`Abc_CommandAbc9DeepSyn`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L4947)

处理函数中出现的符号 · [`Gia_ManDeepSyn`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L4949) · [`Gia_ManDeepSyn2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L4950)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
