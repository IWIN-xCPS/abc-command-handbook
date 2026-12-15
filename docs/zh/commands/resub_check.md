# `resub_check`

[English](../../en/commands/resub_check.md)

核对重代入实例和给定解。

![重代入实例与候选解 → 核对重代入结果 → 判定解是否有效](../figures/resub_check.svg)

## 何时用

问题文件名以 `pla` 结尾时进入专门的 PLA 校验路径。

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
resub_check problem.resub solution.sol
```

## 工作原理

常规模式省略解文件时，程序把问题名末尾的 `.resub` 换为 `.sol`。PLA 路径直接读取问题文件内的解，即使提供第二个文件也不会使用。

组合等价验证把对应输出的差异组成一个查询。能使差异为真的输入就是反例。

## 参数

```text
resub_check [-vh] <file1> <file2>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

核对端口对应关系。达到资源上限时只能保留未决结论。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L76) · [`Abc_CommandResubCheck`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L1018)

处理函数中出现的符号 · [`Res6_ManResubCheck`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L1020) · [`Res6_ManResubCheckPla`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L1021)

[`cec`](cec.md) · [`miter`](miter.md) · [`sat`](sat.md) · [术语表](../glossary.md)
