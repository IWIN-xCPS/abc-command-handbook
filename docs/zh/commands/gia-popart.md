# `&popart`

[English](../../en/commands/gia-popart.md)

选择枢轴信号对主输出分组，并记录组别。`-m` 可把最大分组提取为当前网络。

![枢轴信号 → 划分主输出 → 用 -m 提取最大分组](../figures/gia-popart.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&popart -v
```

输出示例

```text
Selected 10 pivots with more than one fanout (out of 30 CIs and ANDs).
 0 : Pivot =      3  Fanout =      3
 1 : Pivot =      4  Fanout =      3
…
  2 0000000000000000000000000000000000000000000000000000000100111111  PO =      1  FF =      0
The algorithm divided 3 POs into 3 partitions.   Time =     0.00 sec
```

## 工作原理

示例选出 10 个扇出大于 1 的枢轴，向各输出传播位串签名。三个输出的签名各不相同，因此每组只有一个输出。

划分把大问题切成较小的锥或分区。跨区共享节点和边界信号决定各分区怎样重新连接。

## 参数

```text
&popart [-S num] [-imvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-S num` | 选择枢轴节点集合的随机种子 | 0 |
| `-i` | 切换仅允许组合输入作为枢轴 | 否 |
| `-m` | 切换把最大分区设为当前网络 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

保留分区到原网表的对应关系。分区验证的结论依赖边界假设。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L167) · [`Abc_CommandAbc9PoPart`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L4753)

处理函数中出现的符号 · [`Gia_ManFindPoPartition`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L4755)

[`print_io`](print_io.md) · [`print_stats`](print_stats.md) · [`cec`](cec.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
