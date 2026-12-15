# `isat`

[English](../../en/commands/isat.md)

尝试用 Ivy 证明比较电路恒为零。冲突预算限制了对差异输出的搜索。

![比较电路输出 m → Ivy 检查 m = 1 是否可满足 → 无解则 m 恒为零 · 比较电路询问是否存在任一对输出不同的输入。只有无解才能排除所有差异。](../figures/isat.svg)

## 何时用

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`balance`](balance.md) → [`miter`](miter.md)

## 快速上手

```abc
read examples/pilot.blif
strash
balance
miter examples/pilot.blif
isat -v
```

输出示例

```text
SimWords = 0. Rounds = 0. Mem = 0.00 MB.  Classes: Beg = 0. End = 0.
Proof = 1. Counter-example = 0. Fail = 0. FailReal = 0. Zero = 0.
Final = 0. Miter = 0. Total = 32. Mux = 0. (Exor = 0.) SatVars = 24.
…
Class refining   =     0.00 sec
TOTAL RUNTIME    =     0.00 sec
```

## 工作原理

示例把平衡后的网络与原文件组成比较电路。`Proof = 1`、`Counter-example = 0`、`Fail = 0` 表示一次证明成功，未产生反例或未决项。

组合等价验证把对应输出的差异组成一个查询。能使差异为真的输入就是反例。

## 参数

```text
isat [-C num] [-vh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-C num` | 冲突次数上限 | 100000 |
| `-l` | 源码 · 切换更新层级的设置 | — |
| `-z` | 源码 · 选项串包含此字母，未见对应操作分支，避免使用 | — |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

核对端口对应关系。达到资源上限时只能保留未决结论。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L77) · [`Abc_CommandISat`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L202)

处理函数中出现的符号 · [`Abc_NtkIvySat`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L208)

[`cec`](cec.md) · [`miter`](miter.md) · [`sat`](sat.md) · [`read`](read.md) · [`strash`](strash.md) · [`balance`](balance.md) · [术语表](../glossary.md)
