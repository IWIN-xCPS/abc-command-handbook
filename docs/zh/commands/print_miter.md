# `print_miter`

[English](../../en/commands/print_miter.md)

检视差异电路各输出当前可判定的状态。仍未化简的输出需要另行求解。

![一个待检查目标 → 当前尚未判定 → 尝试一个满足赋值 · 问号列统计未决输出。与门在 11 下为真，寻找这个见证则需要另行调用求解器。](../figures/print_miter.svg)

## 何时用

示例准备步骤 · [`read_truth`](read_truth.md) → [`strash`](strash.md)

别名与简写 · `pm`

## 快速上手

```abc
read_truth 8
strash
print_miter
```

输出示例

```text
Miter:  I =     2  N =      1  ? =      1  U =     0  S =     0    0.00 sec
```

## 工作原理

示例的问号列为 1，仍有一个输出要检查。可对该差异函数继续做 SAT 查询。

组合等价验证把对应输出的差异组成一个查询。能使差异为真的输入就是反例。

## 参数

```text
print_miter [-h]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-l` | 源码 · 仅切换 `fUseLibrary`，未见后续使用 | — |
| `-h` | 显示命令用法 | — |

## 易错点

核对端口对应关系。达到资源上限时只能保留未决结论。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L119) · [`Abc_CommandPrintMiter`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L1665)

处理函数中出现的符号 · [`Abc_NtkPrintMiter`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L1671)

[`cec`](cec.md) · [`miter`](miter.md) · [`sat`](sat.md) · [`read_truth`](read_truth.md) · [`strash`](strash.md) · [术语表](../glossary.md)
