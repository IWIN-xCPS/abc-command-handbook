# `&stochsyn`

[English](../../en/commands/gia-stochsyn.md)

对图的局部划分重复运行指定综合脚本，比较不同划分带来的面积和层级变化。只使用可信脚本。

![局部图分区 → 运行可信综合脚本 → 比较面积和层级](../figures/gia-stochsyn.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
read examples/pilot.blif
strash
&get
&stochsyn &b
```

## 工作原理

不同分区给局部优化器暴露的共享节点不同，多轮尝试可能得到不同的全局结果。

GIA 将与图按对象编号紧凑保存，供多数 `&` 命令使用。普通网络与 GIA 各有自己的当前对象。

## 参数

```text
&stochsyn [-NMITSP <num>] [-dcvh] <script>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-N <num>` | 分区支持集的规模上限 | 0 |
| `-M <num>` | 分区规模上限，以 AIG 节点或 LUT 数计 | 1000 |
| `-I <num>` | 迭代次数 | 10 |
| `-T <num>` | 超时时间（秒，0 表示不限时） | 0 |
| `-S <num>` | 用户指定的随机种子（0 ≤ num ≤ 100） | 0 |
| `-P <num>` | 并发进程数，范围为 1 到 100 | 1 |
| `-d` | 脚本支持时，切换考虑延迟的综合 | 否 |
| `-c` | 切换是否计算结构选择 | 否 |
| `-v` | 切换优化摘要输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

在 GIA 中用 `&ps` 观察变化。要继续用普通网络命令，先确认是否需要 `&put` 取回结果。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L152) · [`Abc_CommandAbc9StochSyn`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L5221)

处理函数中出现的符号 · [`Gia_ManStochSyn`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L5223)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
