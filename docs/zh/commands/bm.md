# `bm`

[English](../../en/commands/bm.md)

检查两个布尔网络在端口置换下能否匹配。

![比较 a∧¬b 与 b∧¬a → 交换输入 a 和 b → 置换后函数相同](../figures/bm.svg)

## 何时用

`-P` 只置换输入，此版本在比较简单与门和或门时曾触发断言。

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
bm -P reference.blif candidate.blif
```

## 工作原理

例如 `a ∧ ¬b` 和 `b ∧ ¬a` 只需交换两个输入就能匹配。固定端口顺序的等价检查会给出不同结论。

组合等价验证把对应输出的差异组成一个查询。能使差异为真的输入就是反例。

## 参数

```text
bm [-P] <file1> <file2>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-P` | 检查输入置换等价性（P 等价） | — |
| `-h` | 显示命令用法 | — |

## 易错点

核对端口对应关系。达到资源上限时只能保留未决结论。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L114) · [`Abc_CommandBm`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L1618)

处理函数中出现的符号 · [`Abc_NtkPrepareTwoNtks`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L1650)

[`cec`](cec.md) · [`miter`](miter.md) · [`sat`](sat.md) · [术语表](../glossary.md)
