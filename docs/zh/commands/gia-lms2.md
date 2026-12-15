# `&lms2`

[English](../../en/commands/gia-lms2.md)

迭代考察关键路径根节点的加权割，直到深度不再改善。`-A` 控制每轮可接受的节点增长百分比。

![关键路径根节点 → 评估加权割 → 跟踪深度和节点增长](../figures/gia-lms2.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&lms2 -v
&ps
```

输出示例

```text
LMS2 input recovery: 20 -> 20 gates; level 7 -> 7; time 0.000 s.
LMS2 iteration 1: 20 gates, 7 levels.
LMS: using built-in generated library (673080 bytes); exact winner cache enabled.
…
LMS2: 20 -> 19 ANDs; level 7 -> 4; 4 iterations; time 0.106 s.
pilot    : i/o =     10/      3  and =      19  lev =    4 (   4.00)  mem = 0.00 MB
```

## 工作原理

四轮搜索依次得到 6、5、4、4 层。末轮瞄准 3 层却没有找到可行替换，所以四轮只减少了三层。

GIA 将与图按对象编号紧凑保存，供多数 `&` 命令使用。普通网络与 GIA 各有自己的当前对象。

## 参数

```text
&lms2 [-ADKCNE <num>] [-xavh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-A <num>` | 每轮节点数的最大增长百分比（-1 表示不限） | -1 |
| `-D <num>` | 深度降至此值时停止（-1 表示运行到无改善） | -1 |
| `-K <num>` | 延迟优化和面积恢复使用的最大割大小（4 至 16） | 8 |
| `-C <num>` | 每个关键根节点的割数（2 至 256），辅助节点从 8 开始 | 32 |
| `-N <num>` | 局部实现的最大门数（0 至 64） | 12 |
| `-E <num>` | 精确面积细化的尝试次数（0 表示关闭） | 64 |
| `-x` | 切换原生异或优化，与门和异或门均计一个门、一层 | 否 |
| `-a` | 切换未命中后的恢复与扩大搜索（K ≥ 12，C ≥ 128） | 否 |
| `-v` | 切换优化、时间和缓存统计 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

在 GIA 中用 `&ps` 观察变化。要继续用普通网络命令，先确认是否需要 `&put` 取回结果。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L116) · [`Abc_CommandLmsTwo`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L1752)

处理函数中出现的符号 · [`Lms_TwoPerform`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L1793)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
