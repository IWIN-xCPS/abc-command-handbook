# `xec`

[English](../../en/commands/xec.md)

在含未知值 X 的组合电路间检查等价性。

![含未知值 X 的网络 → 验证 SAT 见证 → 排除虚假差异](../figures/xec.svg)

## 何时用

先核对输入和输出接口，再比较规格与实现。

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
xec spec.v impl.v
```

## 工作原理

对需要复核的 SAT 模型，程序会检查它能否构成有效的含 X 反例。若复核失败，结果降为 `UNDECIDED`，还不能据此断言电路不同。

组合等价验证把对应输出的差异组成一个查询。能使差异为真的输入就是反例。

## 参数

```text
xec [-cfvh] <file1> <file2>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-c` | 切换只用 CaDiCaL 做 SAT 求解 | 否 |
| `-f` | 切换实验性功能 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

核对端口对应关系。达到资源上限时只能保留未决结论。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L102) · [`Abc_CommandRunTest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L251)

处理函数中出现的符号 · [`Acb_NtkRunTest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L253)

[`cec`](cec.md) · [`miter`](miter.md) · [`sat`](sat.md) · [术语表](../glossary.md)
