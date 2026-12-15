# `&cfraig`

[English](../../en/commands/gia-cfraig.md)

只在约束允许的输入上做 SAT 扫描。约束位于输出末尾，值为零表示满足。

![约束输出均为零 → 在合法输入下做 SAT 扫描 → 合并已证等价的节点 · 在独热假设下，任意两个信号不可能同时为 1。去掉约束后，依赖此事实的化简可能不再成立。](../figures/gia-cfraig.svg)

## 何时用

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md) → [`&add1hot`](gia-add1hot.md)

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&add1hot
&cfraig
&ps
```

输出示例

```text
Warning: Appending 1-hotness constraints to the PIs.
pilot    : i/o =     10/      3  and =       2  lev =    2 (   0.67)  mem = 0.00 MB
```

## 工作原理

本例先对主输入添加独热约束，随后只剩两个 AND。这个结果依赖独热假设，不能直接推广到任意输入组合。

组合等价验证把对应输出的差异组成一个查询。能使差异为真的输入就是反例。

## 参数

```text
&cfraig [-WC <num>] [-acvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-W num` | 仿真字数 | 1 |
| `-C num` | 每个节点的最大冲突次数 | 1000 |
| `-a` | 切换是否将约束附加到结果 | 否 |
| `-c` | 切换是否执行内部验证 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

核对端口对应关系。达到资源上限时只能保留未决结论。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L131) · [`Abc_CommandAbc9CFraig`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L3174)

处理函数中出现的符号 · [`Ssc_ManSetDefaultParams`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L3179) · [`Ssc_PerformSweepingConstr`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L3225)

[`cec`](cec.md) · [`miter`](miter.md) · [`sat`](sat.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [`&add1hot`](gia-add1hot.md) · [术语表](../glossary.md)
