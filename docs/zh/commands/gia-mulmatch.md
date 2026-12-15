# `&mulmatch`

[English](../../en/commands/gia-mulmatch.md)

为无符号等宽乘法器生成参考实现并替换当前图。输入应先列 A 再列 B，各操作数和结果均为低位在前。

![先 A 后 B，低位在前 → 构造无符号 A × B → 用参考电路替换当前图](../figures/gia-mulmatch.svg)

## 何时用

示例准备步骤 · [`&read`](gia-read.md)

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
&read mul8.aig
&mulmatch
&cec mul8.aig
```

## 工作原理

先保留原图，再用 `&cec` 对照生成的参考图。若把最高位当作符号位，负数的高位乘积可能与无符号参考不同。

组合等价验证把对应输出的差异组成一个查询。能使差异为真的输入就是反例。

## 参数

```text
&mulmatch [-svh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-s` | 切换优先选择较简单的算术树 | 否 |
| `-v` | 切换打印匹配统计 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

核对端口对应关系。达到资源上限时只能保留未决结论。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L87) · [`Abc_CommandAbc9MulMatch`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L1424)

处理函数中出现的符号 · [`Acec_ManMulMatch`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L1437)

[`cec`](cec.md) · [`miter`](miter.md) · [`sat`](sat.md) · [`&read`](gia-read.md) · [术语表](../glossary.md)
