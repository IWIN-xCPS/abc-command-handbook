# `&acec`

[English](../../en/commands/gia-acec.md)

检查两份算术电路的组合等价性。只有一个文件名时，另一侧取当前 GIA。

![两个算术逻辑锥 → 匹配加法树 → 验证对应输出](../figures/gia-acec.svg)

## 何时用

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md) → [`&write`](gia-write.md)

## 快速上手

```abc
read examples/lab/adder8.blif
strash
&get
&write adder.aig
&acec adder.aig
```

生成文件 · `adder.aig`

输出示例

```text
The adder tree has 14 internal cut points. There is no internal fanouts.
The adder tree has 14 internal cut points. There is no internal fanouts.
Finished computing equivalent nodes.  Time =     0.00 sec
…
Matching of adder trees in LHS and RHS succeeded.  Time =     0.00 sec
Networks are equivalent.  Time =     0.01 sec
```

## 工作原理

示例把加法器写出后与自己比较。加法树匹配成功只是中间结果，最终等价结论看 `Networks are equivalent`。

组合等价验证把对应输出的差异组成一个查询。能使差异为真的输入就是反例。

## 参数

```text
&acec [-CT num] [-mdtbvh] <file1> <file2>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-C num` | 每个节点的最大冲突次数 | 1000 |
| `-T num` | 近似运行时限（秒） | 0 |
| `-m` | 切换使用比较电路或两份独立电路 | two circuits |
| `-d` | 切换是否使用双输出比较电路 | 否 |
| `-t` | 切换是否使用双字比较电路 | 否 |
| `-b` | 切换是否处理 Booth 乘法器 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

核对端口对应关系。达到资源上限时只能保留未决结论。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L131) · [`Abc_CommandAbc9Acec`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L3970)

处理函数中出现的符号 · [`Acec_ManCecSetDefaultParams`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L3976) · [`Gia_ManDemiterDual`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L4047) · [`Acec_Solve`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L4048) · [`Gia_ManDemiterTwoWords`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L4059) · [`Gia_ManDemiterToDual`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L4066)

[`cec`](cec.md) · [`miter`](miter.md) · [`sat`](sat.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [`&write`](gia-write.md) · [术语表](../glossary.md)
