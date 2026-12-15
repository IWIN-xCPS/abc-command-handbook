# `&rewire2`

[English](../../en/commands/gia-rewire2.md)

在改接搜索中加入连续无改善停止条件。外部关心集需与当前图的组合接口兼容。

![候选改接方案 → 评估每次改动 → 连续无改善时停止](../figures/gia-rewire2.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&rewire2 -I 2 -J 1 -T 2
&ps
```

输出示例

```text
Initial target    :    20 (AND2 =    20 Level =   7)
Iteration       1(1) :    20 (AND2 =    20 Level =   7) -> Total solving time =       0.00 sec
Cumulatively reduced area by 0.00 % (20 -> 20) after 1 iterations.
pilot    : i/o =     10/      3  and =      20  lev =    7 (   5.33)  mem = 0.00 MB
```

## 工作原理

`-I 2` 最多允许两轮，`-J 1` 在第一轮无改善时就停止。本例只运行一轮便结束，节点数保持 20。

GIA 将与图按对象编号紧凑保存，供多数 `&` 命令使用。普通网络与 GIA 各有自己的当前对象。

## 参数

```text
&rewire2 [-IJEGDFLRMASTV <num>] [-C <file>] [-csdth]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-I <num>` | 迭代次数（0 表示不限） | 100000 |
| `-J <num>` | 连续达到指定次数的迭代无改善时停止（0 表示关闭） | 8 |
| `-E <num>` | 要为所有节点添加的扇入总数 | 128 |
| `-G <num>` | 要为单个节点添加的扇入数 | 4 |
| `-D <num>` | 要提取的共享除子数（-1 表示不限） | -1 |
| `-F <num>` | 单节点扇入数上限 | 8 |
| `-S <num>` | 随机种子（0 为随机生成，≥ 1 为用户指定） | 1 |
| `-T <num>` | 超时时间，以秒计（0 表示不限） | 0 |
| `-M <num>` | 优化目标（0 为 AIG，1 为映射后网络） | aig |
| `-A <num>` | 选择实验性映射器（0 为 amap，1 为 &nf，2 为 &simap） | 0 |
| `-L <num>` | 局部搜索距离（0 表示不限） | 0 |
| `-R <num>` | 层数约束（0 表示不限，1 表示保持原层数） | 0 |
| `-C <file>` | 指定外部关心集的 AIGER 文件 | — |
| `-V <num>` | 输出详细程度 | 1 |
| `-c` | 切换内部等价性检查 | 否 |
| `-s` | 切换累积结构选择 | 否 |
| `-d` | 切换在映射前运行 dch | 是 |
| `-t` | 切换时序驱动的改接 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

在 GIA 中用 `&ps` 观察变化。要继续用普通网络命令，先确认是否需要 `&put` 取回结果。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L148) · [`Abc_CommandAbc9Rewire2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L4754)

处理函数中出现的符号 · [`Abc_Rewire2ReadInt`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L4765) · [`Gia_AigerRead`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L4841) · [`Gia_ManCiNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L4893) · [`Gia_ManCoNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L4894) · [`Gia_ManRewire2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L4900)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
