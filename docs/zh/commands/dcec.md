# `dcec`

[English](../../en/commands/dcec.md)

通过 DAR 路径检查组合等价性。可直接比较两个设计，也可用 `-m` 检查已有的差异电路。

![两侧输入同为 10 → 与门输出零，或门输出一 → 得到不等价反例](../figures/dcec.svg)

## 何时用

想独立交叉检查一次组合等价结果时，可以与普通 `cec` 的结果对照。

## 快速上手

```abc
dcec examples/flows/and.blif examples/flows/or.blif
```

输出示例

```text
Networks are NOT EQUIVALENT.  Time =     0.01 sec
```

## 工作原理

输入 `10` 时与门输出 0，或门输出 1。这一个赋值就足以解释示例的 `NOT EQUIVALENT`。

组合等价验证把对应输出的差异组成一个查询。能使差异为真的输入就是反例。

## 参数

```text
dcec [-T num] [-C num] [-I num] [-mpsvh] <file1> <file2>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-T num` | 近似运行时限（秒） | 20 |
| `-C num` | 冲突次数上限 | 10000 |
| `-I num` | 子句检查次数上限 | 0 |
| `-p` | 切换自动分区 | 否 |
| `-m` | 切换比较两个网络或求解单个差异电路 | two networks |
| `-s` | 切换仅对差异电路做 SAT 求解或组合使用 FRAIG 与 SAT | FRAIG + SAT |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

核对端口对应关系。达到资源上限时只能保留未决结论。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L108) · [`Abc_CommandDCec`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L1079)

处理函数中出现的符号 · [`Abc_NtkDSat`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L1094) · [`Abc_NtkDarCec`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L1095) · [`Abc_NtkStrash`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L1177) · [`Abc_NtkPrepareTwoNtks`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L1185)

[`cec`](cec.md) · [`miter`](miter.md) · [`sat`](sat.md) · [术语表](../glossary.md)
