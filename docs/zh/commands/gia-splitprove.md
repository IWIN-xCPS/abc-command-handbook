# `&splitprove`

[English](../../en/commands/gia-splitprove.md)

把组合等价问题按条件拆成子问题。一个反例即可否定等价，证明等价则要覆盖所有分支。

![等价性问题 → 按条件分别证明 → 一个反例即可否定等价](../figures/gia-splitprove.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
read examples/lab/and2.blif
strash
&get
&splitprove -P 1
```

## 工作原理

若两个分支分别约束同一信号为 0 和 1，合起来就覆盖原输入空间。证明成立需要两支都成立。

组合等价验证把对应输出的差异组成一个查询。能使差异为真的输入就是反例。

## 参数

```text
&splitprove [-PTIL num] [-svwh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-P num` | 并发进程数 | 1 |
| `-T num` | 每个子问题的运行时限，单位为秒 | 10 |
| `-I num` | 最大迭代次数，0 表示不限 | 0 |
| `-L num` | 求余因子时的最大前瞻范围 | 1 |
| `-s` | 静默计算，不输出报告 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-w` | 切换更详细的日志输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

核对端口对应关系。达到资源上限时只能保留未决结论。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L129) · [`Abc_CommandAbc9SplitProve`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L3761)

处理函数中出现的符号 · [`Cec_GiaSplitTest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L3763)

[`cec`](cec.md) · [`miter`](miter.md) · [`sat`](sat.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
