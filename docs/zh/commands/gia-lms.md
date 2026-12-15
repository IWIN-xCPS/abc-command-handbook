# `&lms`

[English](../../en/commands/gia-lms.md)

用局部结构候选缩短 GIA 深度，并按共享估计回收面积。可用 `-D` 指定达到后停止的深度。

![局部备选结构 → 尝试缩短路径 → 利用共享回收面积](../figures/gia-lms.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&lms -v
&ps
```

输出示例

```text
LMS: using built-in generated library (673080 bytes); exact winner cache enabled.
LMS cuts: 98 pairs, 91 truths, 65 retained; 2 live cut sets, 0.00 MiB; 0.000 s.
LMS target profiles: 65 bindings, 1442 representatives retain 1442 structural alternatives.
…
LMS target: 20 -> 19 ANDs; depth 7 -> 4 (target 4); 4 replacements; 1442 candidates. Cuts 0.025 s; total 0.026 s.
pilot    : i/o =     10/      3  and =      19  lev =    4 (   4.00)  mem = 0.00 MB
```

## 工作原理

示例考察 1442 个候选，实际只做了 4 次替换，净减少 1 个与节点。一次替换可能主要缩短路径，未必能删掉一个门。

GIA 将与图按对象编号紧凑保存，供多数 `&` 命令使用。普通网络与 GIA 各有自己的当前对象。

## 参数

```text
&lms [-D num] [-CBIEPLM num] [-xvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-D num` | 深度降至此值时停止（-1 表示不设停止界限） | — |
| `-C num` | 每个节点保留的割数 | 8 |
| `-B num` | 按此割预算重新收集零余量宏单元（0 表示关闭） | 0 |
| `-I num` | 共享估计轮数 | 4 |
| `-E num` | 每个根节点按排名尝试精确面积评估的次数（0 表示穷举） | 16 |
| `-P num` | 收集与选择的最大轮数，面积无改善时停止 | 1 |
| `-L num` | 时限动态规划模式（0 为稠密，1 为按需，2 为自适应） | 2 |
| `-M num` | 时限表内存预算，单位 MiB（0 表示不限） | 1024 |
| `-x` | 生成或优化原生异或 AIG，与门和异或门均计一个门、一层 | — |
| `-v` | 打印时间、内存和优化统计 | — |
| `-h` | 显示用法 | — |

## 易错点

在 GIA 中用 `&ps` 观察变化。要继续用普通网络命令，先确认是否需要 `&put` 取回结果。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L115) · [`Abc_CommandLmsTarget`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L1658)

处理函数中出现的符号 · [`Abc_NtkRecIsRunning3`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L1688) · [`Abc_NtkRecStartBuiltin3`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L1688) · [`Lms_TargetPerformEx`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L1689) · [`Gia_ManLevelNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L1693) · [`Gia_ManAndNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L1706)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
